"""ボールをつかんで移動・投球するアクションサーバ."""

import collections
import math
import os
import threading
import time

import numpy as np
import rclpy
import yaml

from ament_index_python.packages import get_package_share_directory
from boccia_interfaces.action import MoveBall, ThrowBall
from builtin_interfaces.msg import Duration
from control_msgs.action import FollowJointTrajectory, ParallelGripperCommand
from geometry_msgs.msg import Point, PointStamped, PoseStamped
from moveit.core.robot_state import RobotState
from moveit.planning import MoveItPy, PlanRequestParameters
from moveit_msgs.msg import AttachedCollisionObject, CollisionObject
from rclpy.action import ActionClient, ActionServer, CancelResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from rclpy.time import Time
from scipy.spatial.transform import Rotation
from sensor_msgs.msg import JointState
from shape_msgs.msg import SolidPrimitive
from tf2_geometry_msgs import do_transform_point
from tf2_ros import Buffer, TransformListener
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

from boccia_manipulation import targeting
from boccia_manipulation.throw_math import (
    TILT_JOINT,
    ELBOW_JOINT,
    PAN_JOINT,
    WRIST_BEND_JOINT,
    WRIST_JOINT,
    WRIST_FIXED_ANGLE,
    link1,
    link2,
    plan_swing,
    predict_landing,
)


DOWNWARD_ROLL_PITCH_DEG = (-180.0, 0.0)
DEFAULT_YAW_DEG = -90.0

YAW_SEARCH_RADIUS = 0.12
BALL_COLLISION_MARGIN = 0.005
YAW_SEARCH_STEP_DEG = 15.0

GRIPPER_LINKS = [
    'crane_x7_gripper_base_link',
    'crane_x7_gripper_finger_a_link',
    'crane_x7_gripper_finger_b_link',
]

MOVING_BALL = 'boccia_moving_ball'
FINGER_JOINT = 'crane_x7_gripper_finger_a_joint'

MAX_SHORT_MOVE_JOINT_CHANGE = 0.8

IK_MAX_ITERATIONS = 300
IK_POS_TOLERANCE = 0.0005
IK_ROT_TOLERANCE = 0.005
IK_MAX_STEP = 0.02
IK_DAMPING = 0.05

JOINT_LIMIT_MARGIN = 0.02


class MotionError(Exception):
    """計画または実行に失敗した."""


def normalize_yaw_deg(yaw):
    return (yaw % 180.0) - 180.0 if yaw % 180.0 != 0 else 0.0


def choose_yaw_deg(xy, obstacles):
    nearest = None
    best = YAW_SEARCH_RADIUS

    for ball in obstacles:
        d = np.hypot(
            ball.position.x - xy[0],
            ball.position.y - xy[1],
        )
        if d < best:
            nearest = ball
            best = d

    if nearest is None:
        return DEFAULT_YAW_DEG

    angle = np.degrees(
        np.arctan2(
            nearest.position.y - xy[1],
            nearest.position.x - xy[0],
        )
    )
    return normalize_yaw_deg(angle + 90.0)


class MoveBallServer(Node):

    def __init__(self):
        super().__init__('move_ball_server')

        defaults = [
            ('arm_group', 'arm'),
            ('gripper_group', 'gripper'),
            ('ee_link', 'crane_x7_gripper_base_link'),
            ('planning_frame', 'base_link'),

            ('approach_height', 0.13),
            ('grasp_height', 0.08),  # 互換性のため残す（新しい把持高さ計算では使用しない）
            ('gripper_base_height', 0.1),
            ('lift_height', 0.08),

            ('gripper_open', 0.9),
            ('gripper_close', 0.54),
            ('gripper_holding', 0.61),
            ('grasp_angle_tolerance', 0.06),

            ('release_clearance', -0.008),
            ('push_standoff', 0.02),
            ('push_distance', 0.05),
            ('push_height', 0.08),
            ('push_contact_offset', 0.048),

            ('velocity_scaling', 0.3),
            ('acceleration_scaling', 0.3),
            ('gripper_velocity_scaling', 0.1),
            ('push_velocity_scaling', 0.1),

            ('table_surface_z', 0.0),
            ('return_home', True),
            ('recover_on_error', True),

            ('court_config', ''),
            ('keepout_height', 0.07),

            ('swing_accel', 5.0),
            ('swing_start_delay', 0.3),
            ('underhand_open_lead', 0.1),

            ('throw_table', ''),

            (
                'arm_controller',
                '/crane_x7_arm_controller/follow_joint_trajectory',
            ),
            (
                'gripper_controller',
                '/crane_x7_gripper_controller/gripper_cmd',
            ),
        ]

        for name, default in defaults:
            self.declare_parameter(name, default)

        self.p = {
            name: self.get_parameter(name).value
            for name, _ in defaults
        }

        if not self.p['court_config']:
            raise RuntimeError(
                'court_config パラメータに court.yaml のパスを指定してください'
            )

        with open(self.p['court_config']) as f:
            self.court = yaml.safe_load(f)

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        self.moveit = MoveItPy(node_name='move_ball_moveit')
        self.arm = self.moveit.get_planning_component(
            self.p['arm_group']
        )
        self.gripper = self.moveit.get_planning_component(
            self.p['gripper_group']
        )

        group = self.moveit.get_robot_model().get_joint_model_group(
            self.p['arm_group']
        )

        self.arm_joint_names = list(group.active_joint_model_names)

        bounds = group.active_joint_model_bounds
        self.joint_min = np.array(
            [b[0].min_position for b in bounds]
        )
        self.joint_max = np.array(
            [b[0].max_position for b in bounds]
        )

        self.joint_low = self.joint_min + JOINT_LIMIT_MARGIN
        self.joint_high = self.joint_max - JOINT_LIMIT_MARGIN

        self.yaw = DEFAULT_YAW_DEG
        self.attached = None

        self.free_params = self.plan_params('ompl_rrtc')
        self.short_params = self.plan_params('pilz_ptp')
        self.push_params = self.plan_params('pilz_ptp')

        self.push_params.max_velocity_scaling_factor = (
            self.p['push_velocity_scaling']
        )
        self.push_params.max_acceleration_scaling_factor = (
            self.p['acceleration_scaling']
        )

        self.gripper_params = self.plan_params('ompl_rrtc')
        self.gripper_params.max_velocity_scaling_factor = (
            self.p['gripper_velocity_scaling']
        )
        self.gripper_params.max_acceleration_scaling_factor = (
            self.p['gripper_velocity_scaling']
        )

        self.add_table_to_planning_scene()

        callback_group = ReentrantCallbackGroup()

        self.server = ActionServer(
            self,
            MoveBall,
            '/boccia/move_ball',
            self.execute,
            cancel_callback=lambda _: CancelResponse.ACCEPT,
            callback_group=callback_group,
        )

        self.throw_server = ActionServer(
            self,
            ThrowBall,
            '/boccia/throw_ball',
            self.execute_throw,
            cancel_callback=lambda _: CancelResponse.ACCEPT,
            callback_group=callback_group,
        )

        self.arm_client = ActionClient(
            self,
            FollowJointTrajectory,
            self.p['arm_controller'],
            callback_group=callback_group,
        )

        self.gripper_client = ActionClient(
            self,
            ParallelGripperCommand,
            self.p['gripper_controller'],
            callback_group=callback_group,
        )

        self.joint_log = collections.deque(maxlen=2000)
        self.joint_motion_log = collections.deque(maxlen=20)
        self.joint_log_lock = threading.Lock()

        self.create_subscription(
            JointState,
            '/joint_states',
            self.on_joint_states,
            50,
            callback_group=callback_group,
        )

        self.get_logger().info(
            'MoveBall / ThrowBall アクションサーバを起動しました'
        )

    # ---------------------------------------------------------
    # MoveIt の準備
    # ---------------------------------------------------------

    def plan_params(self, namespace):
        params = PlanRequestParameters(self.moveit, namespace)
        params.max_velocity_scaling_factor = self.p['velocity_scaling']
        params.max_acceleration_scaling_factor = (
            self.p['acceleration_scaling']
        )
        return params

    def set_box(self, name, center, size, add=True):
        obj = CollisionObject()
        obj.id = name
        obj.header.frame_id = self.p['planning_frame']

        if add:
            obj.primitives.append(
                SolidPrimitive(
                    type=SolidPrimitive.BOX,
                    dimensions=list(size),
                )
            )

            pose = PoseStamped().pose
            pose.position.x, pose.position.y, pose.position.z = center
            pose.orientation.w = 1.0

            obj.primitive_poses.append(pose)
            obj.operation = CollisionObject.ADD
        else:
            obj.operation = CollisionObject.REMOVE

        with self.moveit.get_planning_scene_monitor().read_write() as scene:
            scene.apply_collision_object(obj)
            scene.current_state.update()

    def add_table_to_planning_scene(self):
        z = self.p['table_surface_z'] - 0.05 - 0.015
        self.set_box(
            'boccia_table',
            (0.0, 0.0, z),
            (2.0, 2.0, 0.1),
        )

    def set_court_keepout(self, add):
        court = self.court['court']

        if court['yaw'] != 0.0:
            raise MotionError(
                'court.yaml の yaw が 0 以外の場合はまだ対応していません'
            )

        h = self.p['keepout_height']

        center = (
            court['origin']['x'] + court['length'] / 2,
            court['origin']['y'] + court['width'] / 2,
            court['surface_z'] + h / 2,
        )

        self.set_box(
            'boccia_court_keepout',
            center,
            (court['length'], court['width'], h),
            add,
        )

    def set_ball(self, name, position, diameter, add=True):
        obj = CollisionObject()
        obj.id = name
        obj.header.frame_id = self.p['planning_frame']

        if add:
            radius = diameter / 2 + BALL_COLLISION_MARGIN

            obj.primitives.append(
                SolidPrimitive(
                    type=SolidPrimitive.SPHERE,
                    dimensions=[radius],
                )
            )

            pose = PoseStamped().pose
            pose.position.x = position.x
            pose.position.y = position.y
            pose.position.z = position.z
            pose.orientation.w = 1.0

            obj.primitive_poses.append(pose)
            obj.operation = CollisionObject.ADD
        else:
            obj.operation = CollisionObject.REMOVE

        with self.moveit.get_planning_scene_monitor().read_write() as scene:
            scene.apply_collision_object(obj)
            scene.current_state.update()

    def attach_ball(self, name, position, diameter, attach=True):
        self.get_logger().info(
        f'attach_ball: name={name}, position={position}, attach={attach}'
        )
        aco = AttachedCollisionObject()
        aco.link_name = self.p['ee_link']
        aco.touch_links = GRIPPER_LINKS
        aco.object.id = name
        aco.object.header.frame_id = self.p['planning_frame']

        if attach:
            radius = diameter / 2

            aco.object.primitives.append(
                SolidPrimitive(
                    type=SolidPrimitive.SPHERE,
                    dimensions=[radius],
                )
            )

            pose = PoseStamped().pose
            pose.position.x = position.x
            pose.position.y = position.y
            pose.position.z = position.z
            pose.orientation.w = 1.0

            aco.object.primitive_poses.append(pose)
            aco.object.operation = CollisionObject.ADD
        else:
            aco.object.operation = CollisionObject.REMOVE

                    # planning_frame から ee_link への変換を取得
            with self.moveit.get_planning_scene_monitor().read_only() as scene:
                state = scene.current_state
                state.update()
                ee_transform = state.get_global_link_transform(
                    self.p['ee_link']
                )

            # ボールのワールド座標
            ball_position = np.array([
                position.x,
                position.y,
                position.z,
            ])

            # ee_link 基準の相対座標に変換
            relative_position = ee_transform[:3, :3].T @ (
                ball_position - ee_transform[:3, 3]
            )

            pose = PoseStamped().pose
            pose.position.x = float(relative_position[0])
            pose.position.y = float(relative_position[1])
            pose.position.z = float(relative_position[2])
            pose.orientation.w = 1.0

            aco.object.primitive_poses.append(pose)

    def clear_balls(self, names):
        if self.attached is not None:
            self.attach_ball(
                self.attached,
                None,
                0.0,
                attach=False,
            )

        for name in names:
            self.set_ball(name, None, 0.0, add=False)

    # ---------------------------------------------------------
    # 動作の部品
    # ---------------------------------------------------------

    def hand_rotation(self):
        return Rotation.from_euler(
            'xyz',
            (*DOWNWARD_ROLL_PITCH_DEG, self.yaw),
            degrees=True,
        )

    def ee_pose(self, x, y, z):
        pose = PoseStamped()
        pose.header.frame_id = self.p['planning_frame']

        pose.pose.position.x = x
        pose.pose.position.y = y
        pose.pose.position.z = z

        q = self.hand_rotation().as_quat()

        pose.pose.orientation.x = q[0]
        pose.pose.orientation.y = q[1]
        pose.pose.orientation.z = q[2]
        pose.pose.orientation.w = q[3]

        return pose

    def run(self, component, params, what, group):
        result = component.plan(single_plan_parameters=params)

        if not result:
            raise MotionError(f'{what} の計画に失敗しました')

        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            for state, _time in result.trajectory:
                if scene.is_state_colliding(
                    robot_state=state,
                    joint_model_group_name=group,
                    verbose=True,
                ):
                    raise MotionError(
                        f'{what} の経路が他のボールなどに当たります'
                    )

        success = self.moveit.execute(
            result.trajectory,
            controllers=[],
        )

        self.get_logger().info(
            f'{what}: '
            f'MoveIt execute result = {success!r}, '
            f'type = {type(success)}, '
            f'bool = {bool(success)}'
        )

        if not success:
            raise MotionError(
                f'{what} の実行に失敗しました: {success!r}'
            )

    def move_hand(self, x, y, z, short, what, params=None):
        pose = self.ee_pose(x, y, z)

        if not short:
            self.arm.set_goal_state(
                pose_stamped_msg=pose,
                pose_link=self.p['ee_link'],
            )
            self.run_free(what)
            return

        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            start = np.asarray(
                scene.current_state.get_joint_group_positions(
                    self.p['arm_group']
                )
            )

        state = RobotState(self.moveit.get_robot_model())
        goal = self.solve_ik_near(
            state,
            start,
            np.array([x, y, z]),
        )

        if goal is None:
            self.get_logger().warning(
                f'{what}: 近くの関節角が見つからないため自由移動に切り替えます'
            )
            self.arm.set_goal_state(
                pose_stamped_msg=pose,
                pose_link=self.p['ee_link'],
            )
            self.run_free(what)
            return

        jump = float(np.max(np.abs(goal - start)))

        if jump > MAX_SHORT_MOVE_JOINT_CHANGE:
            raise MotionError(
                f'{what} で関節が大きく動きすぎます ({jump:.2f} rad)'
            )

        self.arm.set_goal_state(robot_state=state)
        self.run(
            self.arm,
            params or self.short_params,
            what,
            self.p['arm_group'],
        )

    def solve_ik_near(self, state, start, target_pos):
        group = self.p['arm_group']
        ee = self.p['ee_link']

        target_rot = self.hand_rotation()
        q = start.copy()

        for _ in range(IK_MAX_ITERATIONS):
            state.set_joint_group_positions(group, q)
            state.update()

            tf = state.get_global_link_transform(ee)

            pos_err = target_pos - tf[:3, 3]

            rot_err = (
                target_rot
                * Rotation.from_matrix(tf[:3, :3]).inv()
            ).as_rotvec()

            if (
                np.linalg.norm(pos_err) < IK_POS_TOLERANCE
                and np.linalg.norm(rot_err) < IK_ROT_TOLERANCE
            ):
                return q

            err = np.concatenate([pos_err, rot_err])

            norm = np.linalg.norm(err)
            if norm > IK_MAX_STEP:
                err *= IK_MAX_STEP / norm

            jac = state.get_jacobian(group, np.zeros(3))

            q = q + jac.T @ np.linalg.solve(
                jac @ jac.T + IK_DAMPING**2 * np.eye(6),
                err,
            )

            q = np.clip(q, self.joint_low, self.joint_high)

        return None

    def hand_collides(self, xy, z, yaw, finger_angle):
        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            start = np.asarray(
                scene.current_state.get_joint_group_positions(
                    self.p['arm_group']
                )
            )

        state = RobotState(self.moveit.get_robot_model())

        saved_yaw = self.yaw
        self.yaw = yaw

        try:
            q = self.solve_ik_near(
                state,
                start,
                np.array([xy[0], xy[1], z]),
            )
        finally:
            self.yaw = saved_yaw

        if q is None:
            return True

        state.set_joint_group_positions(self.p['arm_group'], q)
        state.set_joint_group_positions(
            self.p['gripper_group'],
            [finger_angle],
        )
        state.update()

        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            arm_collision = scene.is_state_colliding(
                robot_state=state,
                joint_model_group_name=self.p['arm_group'],
                verbose=True,
            )

            gripper_collision = scene.is_state_colliding(
                robot_state=state,
                joint_model_group_name=self.p['gripper_group'],
                verbose=True,
            )

        return arm_collision or gripper_collision

    def find_free_yaw(self, checks, preferred, what):
        offsets = [0.0]

        for k in range(1, int(90 / YAW_SEARCH_STEP_DEG) + 1):
            offsets += [
                k * YAW_SEARCH_STEP_DEG,
                -k * YAW_SEARCH_STEP_DEG,
            ]

        for offset in offsets:
            yaw = normalize_yaw_deg(preferred + offset)

            if not any(
                self.hand_collides(xy, z, yaw, finger)
                for xy, z, finger in checks
            ):
                return yaw

        raise MotionError(
            f'{what}: どの手首の向きでも指が他のボールなどに当たります'
        )

    def run_free(self, what):
        #self.set_court_keepout(True)
        self.run(self.arm, self.free_params, what, self.p['arm_group'])
        """try:
            self.run(
                self.arm,
                self.free_params,
                what,
                self.p['arm_group'],
            )
        finally:
            self.set_court_keepout(False)"""

    def move_home(self):
        self.arm.set_start_state_to_current_state()
        self.arm.set_goal_state(configuration_name='home')
        self.run_free('home への移動')

    def set_gripper(self, angle, what):
        self.gripper.set_start_state_to_current_state()

        state = RobotState(self.moveit.get_robot_model())
        state.set_joint_group_positions(
            self.p['gripper_group'],
            [angle],
        )

        self.gripper.set_goal_state(robot_state=state)

        self.run(
            self.gripper,
            self.gripper_params,
            what,
            self.p['gripper_group'],
        )

    def grasp_ball(self):
        try:
            self.set_gripper(
                self.p['gripper_close'],
                'グリッパーを閉じる',
            )
        except MotionError:
            pass

        time.sleep(0.3)

        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            angle = float(
                scene.current_state.get_joint_group_positions(
                    self.p['gripper_group']
                )[0]
            )

        holding = self.p['gripper_holding']

        if abs(angle - holding) > self.p['grasp_angle_tolerance']:
            raise MotionError(
                f'ボールをつかめませんでした (指の角度 {angle:.2f} rad)'
            )

    def to_planning_frame(self, point: Point, frame: str):
        if not frame or frame == self.p['planning_frame']:
            return point

        tf = self.tf_buffer.lookup_transform(
            self.p['planning_frame'],
            frame,
            Time(),
        )

        return do_transform_point(
            PointStamped(point=point),
            tf,
        ).point

    def on_joint_states(self, msg):
        stamp = Time.from_msg(msg.header.stamp).nanoseconds * 1e-9
        positions = dict(zip(msg.name, msg.position))
        velocities = dict(zip(msg.name, msg.velocity))

        with self.joint_log_lock:
            if not velocities and self.joint_motion_log:
                previous_stamp, previous_positions, _ = self.joint_motion_log[-1]
                dt = stamp - previous_stamp
                if dt > 1e-6:
                    velocities = {
                        name: (position - previous_positions[name]) / dt
                        for name, position in positions.items()
                        if name in previous_positions
                    }

            self.joint_log.append((stamp, positions))
            self.joint_motion_log.append(
                (stamp, positions, velocities)
            )

    def current_swing_state(self):
        """現在の投球関節角・角速度・角加速度を取得する.

        角度は MoveIt の現在状態、速度は /joint_states、加速度は
        直近2サンプルの角速度差分から求める。
        """
        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            q = np.asarray(
                scene.current_state.get_joint_group_positions(
                    self.p['arm_group']
                ),
                dtype=float,
            )

        positions = dict(zip(self.arm_joint_names, q))

        with self.joint_log_lock:
            samples = list(self.joint_motion_log)

        if len(samples) < 2:
            raise MotionError(
                '/joint_states の初期状態を2回以上取得できていません'
            )

        velocities = samples[-1][2]
        t0, _p0, v0 = samples[-2]
        t1, _p1, v1 = samples[-1]
        dt = t1 - t0
        if dt <= 1e-6:
            raise MotionError(
                '/joint_states の時刻差が小さく、角加速度を計算できません'
            )

        accelerations = {}
        for joint in set(v0) | set(v1):
            if joint in v0 and joint in v1:
                accelerations[joint] = (
                    float(v1[joint]) - float(v0[joint])
                ) / dt

        required_velocity_joints = (
            PAN_JOINT,
            TILT_JOINT,
            ELBOW_JOINT,
            WRIST_BEND_JOINT,
        )
        missing_velocity = [
            joint for joint in required_velocity_joints
            if joint not in velocities
        ]
        missing_acceleration = [
            joint for joint in (TILT_JOINT, ELBOW_JOINT, WRIST_BEND_JOINT)
            if joint not in accelerations
        ]
        if missing_velocity or missing_acceleration:
            missing = missing_velocity + missing_acceleration
            raise MotionError(
                '関節速度・加速度を取得できません: ' + ', '.join(missing)
            )

        def value(mapping, joint):
            result = float(mapping[joint])

            if not np.isfinite(result):
                raise MotionError(
                    f'{joint} の関節状態が有限値ではありません'
                )

            return result

        return {
            'tilt': value(positions, TILT_JOINT),
            'elbow': value(positions, ELBOW_JOINT),
            'bend': value(positions, WRIST_BEND_JOINT),

            'tilt_speed': value(velocities, TILT_JOINT),
            'elbow_speed': value(velocities, ELBOW_JOINT),
            'bend_speed': value(velocities, WRIST_BEND_JOINT),
            'angle_speed': value(velocities, PAN_JOINT),

            'tilt_accele': value(accelerations, TILT_JOINT),
            'elbow_accele': value(accelerations, ELBOW_JOINT),
            'bend_accele': value(accelerations, WRIST_BEND_JOINT),
        }

    def add_obstacles(self, goal_ball, obstacles):
        diameter = (
            goal_ball.diameter
            or self.court['ball']['diameter']
        )

        names = [
            f'boccia_obstacle_{i}'
            for i in range(len(obstacles))
        ]

        for name, other in zip(names, obstacles):
            self.set_ball(
                name,
                other.position,
                other.diameter or diameter,
            )

        names.append(MOVING_BALL)

        self.set_ball(
            MOVING_BALL,
            goal_ball.position,
            diameter,
        )

        return names, diameter

    def gripper_base_z(self, ball_z, diameter):
        """床面（ボール底面）から指定高さにグリッパ根本を置く。"""
        radius = float(diameter) / 2.0
        return float(ball_z) - radius + self.p['gripper_base_height']

    def pick_up(self, stage, ball, diameter, pick_yaw):
        p = self.p

        base_z = self.gripper_base_z(ball.z, diameter)

        stage('approach')

        self.yaw = pick_yaw

        self.set_gripper(
            p['gripper_open'],
            'グリッパーを開く',
        )

        self.move_hand(
            ball.x,
            ball.y,
            base_z + p['approach_height'],
            False,
            'ボールの上への移動',
        )

        stage('grasp')

        self.set_ball(MOVING_BALL, None, 0.0, add=False)

        self.move_hand(
            ball.x,
            ball.y,
            base_z,
            True,
            'つかむ高さへの下降',
        )

        self.grasp_ball()

        self.attach_ball(
            MOVING_BALL,
            ball,
            diameter,
        )

        stage('lift')

        self.move_hand(
            ball.x,
            ball.y,
            base_z + p['lift_height'],
            True,
            '持ち上げ',
        )

    def finish_with_error(
        self,
        goal_handle,
        result,
        error,
        names,
        preserve_held_ball=False,
       ):
        # 投球中に失敗した場合、まだボールを保持しているなら
        # グリッパーを開いてホームへ戻す自動復旧は行わない。
        # これにより、振り始め前の計画エラーでボールを落とすことを防ぐ。
        try:
            if preserve_held_ball and self.attached == MOVING_BALL:
                for name in names:
                    if name != MOVING_BALL:
                        self.set_ball(name, None, 0.0, add=False)
            else:
                self.clear_balls(names)
        except Exception as e:
            self.get_logger().error(
                f'衝突オブジェクトの後片付けに失敗しました: {e}'
            )

        should_recover = (
            self.p['recover_on_error']
            and not (preserve_held_ball and self.attached == MOVING_BALL)
        )

        if should_recover:
            try:
                self.set_gripper(
                    self.p['gripper_open'],
                    '後片付け: グリッパーを開く',
                )
                self.move_home()
            except Exception as e:
                self.get_logger().error(
                    f'後片付けにも失敗しました: {e}'
                )

        if not isinstance(error, MotionError):
            self.get_logger().error(
                f'想定外のエラー: {error!r}'
            )
            error = MotionError(f'想定外のエラー: {error}')

        self.get_logger().error(str(error))

        result.success = False
        result.message = str(error)

        if goal_handle.is_cancel_requested:
            goal_handle.canceled()
        else:
            goal_handle.abort()

        return result

    def stage_reporter(self, goal_handle, feedback_type):
        def stage(name):
            if goal_handle.is_cancel_requested:
                raise MotionError('キャンセルされました')

            feedback = feedback_type()
            feedback.stage = name
            goal_handle.publish_feedback(feedback)

            self.get_logger().info(f'  {name}')

        return stage

    # ---------------------------------------------------------
    # MoveBall アクション
    # ---------------------------------------------------------

    def execute(self, goal_handle):
        goal = goal_handle.request

        push = goal.mode == MoveBall.Goal.MODE_PUSH
        ball = goal.ball.position

        target = self.to_planning_frame(
            goal.target,
            goal.target_frame,
        )

        stage = self.stage_reporter(
            goal_handle,
            MoveBall.Feedback,
        )

        p = self.p
        obstacles = list(goal.obstacles)

        push_dir = np.array([target.x, target.y])
        push_dir /= max(np.linalg.norm(push_dir), 1e-6)

        place_xy = np.array([target.x, target.y]) - (
            push_dir * p['push_distance'] if push else 0
        )

        place_z = ball.z

        names, diameter = self.add_obstacles(
            goal.ball,
            obstacles,
        )

        pick_base_z = self.gripper_base_z(ball.z, diameter)
        place_base_z = self.gripper_base_z(place_z, diameter)

        result = MoveBall.Result()

        try:
            stage('check')

            self.set_ball(
                MOVING_BALL,
                None,
                0.0,
                add=False,
            )

            fingers = (
                p['gripper_open'],
                p['gripper_holding'],
            )

            pick_yaw = self.find_free_yaw(
                [
                    (
                        (ball.x, ball.y),
                        pick_base_z,
                        f,
                    )
                    for f in fingers
                ],
                choose_yaw_deg(
                    (ball.x, ball.y),
                    obstacles,
                ),
                'つかむ場所',
            )

            place_yaw = self.find_free_yaw(
                [
                    (
                        place_xy,
                        place_base_z,
                        f,
                    )
                    for f in fingers
                ],
                choose_yaw_deg(place_xy, obstacles),
                '置く場所',
            )

            push_yaw = normalize_yaw_deg(
                np.degrees(
                    np.arctan2(push_dir[1], push_dir[0])
                ) + 90.0
            )

            if push:
                offset = p['push_contact_offset']

                behind = (
                    place_xy
                    - push_dir * (offset + p['push_standoff'])
                )

                front = (
                    np.array([target.x, target.y])
                    - push_dir * offset
                )

                z = place_base_z + p['push_height']

                for xy in (
                    behind,
                    (behind + front) / 2,
                    front,
                ):
                    if self.hand_collides(
                        xy,
                        z,
                        push_yaw,
                        0.0,
                    ):
                        raise MotionError(
                            '押し出す道筋で手が他のボールなどに当たります'
                        )
            self.set_ball(MOVING_BALL, ball, diameter)

            self.pick_up(
                stage,
                ball,
                diameter,
                pick_yaw,
            )

            stage('transport')

            self.yaw = place_yaw

            self.move_hand(
                *place_xy,
                place_base_z + p['lift_height'],
                False,
                '目標の上への移動',
            )

            stage('release')

            self.move_hand(
                *place_xy,
                place_base_z + p['release_clearance'],
                True,
                '置く高さへの下降',
            )

            self.attach_ball(
                MOVING_BALL,
                None,
                0.0,
                attach=False,
            )

            self.set_gripper(
                p['gripper_open'],
                'グリッパーを開く',
            )

            stage('retreat')

            self.move_hand(
                *place_xy,
                place_base_z + p['approach_height'],
                True,
                '真上への退避',
            )

            if push:
                stage('push')

                self.yaw = push_yaw

                carry_z = (
                    place_base_z
                    + p['lift_height']
                )

                self.move_hand(
                    *behind,
                    carry_z,
                    False,
                    'ボールの後ろの上への移動',
                )

                self.set_gripper(
                    0.0,
                    'グリッパーを閉じる',
                )

                self.move_hand(
                    *behind,
                    z,
                    True,
                    'ボールの後ろへの下降',
                )

                self.move_hand(
                    *front,
                    z,
                    True,
                    '押し出し',
                    self.push_params,
                )

                self.move_hand(
                    *front,
                    carry_z,
                    True,
                    '押し出し後の退避',
                )

            if p['return_home']:
                stage('home')
                self.move_home()

        except Exception as e:
            return self.finish_with_error(
                goal_handle,
                result,
                e,
                names,
            )

        self.clear_balls(names)

        result.success = True
        result.message = (
            f'完了 ({"push" if push else "place"})'
        )

        goal_handle.succeed()
        return result

    # ---------------------------------------------------------
    # 投球計算・実行
    # ---------------------------------------------------------

    
    def arm_joints(self, direction, tilt, elbow, bend):
        """plan_swing の角度をロボットの関節角に対応させる."""
        angles = {
            PAN_JOINT: direction,
            TILT_JOINT: tilt,
            ELBOW_JOINT: elbow,
            WRIST_BEND_JOINT: bend,
            WRIST_JOINT: WRIST_FIXED_ANGLE,
        }

        q = np.array(
            [
                angles.get(name, 0.0)
                for name in self.arm_joint_names
            ],
            dtype=float,
        )

        return self.arm_joint_names, q

    def ball_center(self, direction, tilt, elbow, bend):
        """指定した関節角におけるボール中心位置を計算する."""
        # 指定した関節角度から関節ベクトルを作成
        _, q = self.arm_joints(
            direction,
            tilt,
            elbow,
            bend,
        )

        # 順運動学を計算
        state = RobotState(self.moveit.get_robot_model())
        state.set_joint_group_positions(
            self.p['arm_group'],
            q,
        )
        state.update()

        # グリッパ先端の位置を取得
        tf = state.get_global_link_transform(self.p['ee_link'])

        # ボール中心位置
        ball_position = np.array([
            tf[0, 3],
            tf[1, 3],
            self.court['court']['surface_z']
            + self.court['ball']['diameter'] / 2,
        ])

        self.get_logger().info(
            f'[DEBUG] fixed ball center={ball_position}'
        )
        return ball_position
    def predict_throw(self, direction, release_point):
        """リリース時の位置と速度から着地点を予測する."""
        (
            _t,
            tilt,
            elbow,
            bend,
            tilt_vel,
            elbow_vel,
            bend_vel,
        ) = release_point

        position = self.ball_center(
            direction,
            tilt,
            elbow,
            bend,
        )

        eps = 1e-5

        next_position = self.ball_center(
            direction,
            tilt + tilt_vel * eps,
            elbow + elbow_vel * eps,
            bend + bend_vel * eps,
        )

        ball_velocity = (next_position - position) / eps

        self.get_logger().info(
            f'[DEBUG] release_point={release_point}'
        )
        self.get_logger().info(
            f'[DEBUG] gripper_base_height={self.p["gripper_base_height"]}'
        )
        self.get_logger().info(
            f'[DEBUG] surface_z={self.court["court"]["surface_z"]}'
        )

        return predict_landing(
            position,
            ball_velocity,
            self.court['ball']['diameter'] / 2,
            self.court['court']['surface_z'],
        )

    def now_s(self):
        return self.get_clock().now().nanoseconds * 1e-9

    def send_swing(self, direction, plan):
        """plan_swing の全 points を FollowJointTrajectory に渡す."""
        names = self.arm_joint_names

        traj = JointTrajectory()
        traj.joint_names = list(names)

        start = self.now_s() + self.p['swing_start_delay']

        traj.header.stamp = Time(
            nanoseconds=int(start * 1e9)
        ).to_msg()

        for point_data in plan.points:
            (
                t,
                tilt,
                elbow,
                bend,
                tilt_vel,
                elbow_vel,
                bend_vel,
            ) = point_data

            _, q = self.arm_joints(
                direction,
                tilt,
                elbow,
                bend,
            )

            v = np.zeros(len(names))

            v[names.index(TILT_JOINT)] = tilt_vel
            v[names.index(ELBOW_JOINT)] = elbow_vel
            v[names.index(WRIST_BEND_JOINT)] = bend_vel

            sec = int(t)
            nanosec = int(round((t - sec) * 1e9))
            if nanosec >= 1_000_000_000:
                sec += 1
                nanosec -= 1_000_000_000

            traj_point = JointTrajectoryPoint()
            traj_point.positions = q.tolist()
            traj_point.velocities = v.tolist()
            traj_point.time_from_start = Duration(
                sec=sec,
                nanosec=nanosec,
            )

            traj.points.append(traj_point)

        goal = FollowJointTrajectory.Goal()
        goal.trajectory = traj

        if not self.arm_client.wait_for_server(timeout_sec=5.0):
            raise MotionError(
                'アームのコントローラに接続できません'
            )

        future = self.arm_client.send_goal_async(goal)

        return start, future

    def open_gripper_now(self):
        goal = ParallelGripperCommand.Goal()

        goal.command.name = [FINGER_JOINT]
        goal.command.position = [self.p['gripper_open']]
        goal.command.effort = [10.0]

        return self.gripper_client.send_goal_async(goal)

    def measured_release_position(self, after):
        """指が開いた時点の肘角度から実際のリリース距離を求める."""
        with self.joint_log_lock:
            log = list(self.joint_log)

        threshold = self.p['gripper_open'] - 0.02

        for stamp, joints in log:
            if stamp < after:
                continue

            finger = joints.get(FINGER_JOINT, 0.0)

            if finger <= threshold:
                continue

            elbow = joints.get(ELBOW_JOINT, float('nan'))

            if not np.isfinite(elbow):
                return float('nan')

            distance_squared = (
                link1**2
                + link2**2
                + 2.0 * link1 * link2 * math.cos(elbow)
            )

            return math.sqrt(max(0.0, distance_squared))

        return float('nan')

    def release_position_from_tilt(self, tilt):
        """投球テーブルの release_tilt [rad] を距離 [m] に変換する."""
        elbow = math.pi - 2.0 * tilt

        distance_squared = (
            link1**2
            + link2**2
            + 2.0 * link1 * link2 * math.cos(elbow)
        )

        return math.sqrt(max(0.0, distance_squared))

    def choose_aim(self, goal, result):
        """投球テーブルから投球条件を決める."""
        path = self.p['throw_table'] or os.path.join(
            get_package_share_directory('boccia_manipulation'),
            'config',
            'throw_table.yaml',
        )

        entries = (
            targeting.load_table(path)
            if os.path.exists(path)
            else []
        )

        styles = {
            ThrowBall.Goal.STYLE_OVERHAND: ('overhand',),
            ThrowBall.Goal.STYLE_UNDERHAND: ('underhand',),
        }.get(
            goal.style,
            targeting.STYLES,
        )

        if not [e for e in entries if e.style in styles]:
            return (
                f'投球テーブル {path} に '
                f'{"・".join(styles)} の記録がありません'
            )

        chosen = targeting.aim(
            entries,
            goal.target.x,
            goal.target.y,
            styles,
        )

        if chosen is None:
            reach = targeting.reach_range(entries, styles)

            if reach is None:
                return '投球テーブルに有効な記録がありません'

            distance = math.hypot(
                goal.target.x,
                goal.target.y,
            )

            return (
                f'目標までの距離 {distance:.3f} m は、'
                f'投球テーブルの範囲 '
                f'{reach[0]:.3f}〜{reach[1]:.3f} m の外です'
            )

        result.style = (
            ThrowBall.Goal.STYLE_UNDERHAND
            if chosen.style == 'underhand'
            else ThrowBall.Goal.STYLE_OVERHAND
        )

        result.direction = chosen.direction
        result.swing_speed = chosen.speed

        result.release_position = (
            self.release_position_from_tilt(
                chosen.release_tilt
            )
        )

        result.expected_spread = chosen.spread

        return None

    def check_swing_joint_limits(self, direction, plan):
        """軌道中の全関節角が可動範囲内か確認する."""
        for index, point in enumerate(plan.points):
            _, tilt, elbow, bend = point[:4]

            names, q = self.arm_joints(
                direction,
                tilt,
                elbow,
                bend,
            )

            outside = []

            for name, angle in zip(names, q):
                joint_index = self.arm_joint_names.index(name)

                lo = self.joint_min[joint_index]
                hi = self.joint_max[joint_index]

                if not lo - 1e-6 <= angle <= hi + 1e-6:
                    outside.append(
                        f'{name}={angle:.3f} '
                        f'(範囲 {lo:.3f}〜{hi:.3f})'
                    )

            if outside:
                raise MotionError(
                    f'投球軌道の {index} 番目の点が関節範囲外です: '
                    + ', '.join(outside)
                )

    def move_to_swing_start(self, direction, plan):
        """plan_swing の最初の姿勢へ MoveIt で移動する."""

        # 振り始めの関節角度を取得
        first = plan.points[0]

        _, q_start = self.arm_joints(
            direction,
            first[1],
            first[2],
            first[3],
        )

        # 関節名を取得
        robot_model = self.moveit.get_robot_model()
        joint_group = robot_model.get_joint_model_group(
            self.p['arm_group']
        )
        joint_names = joint_group.active_joint_model_names

        # 関節角度を表示
        for name, angle in zip(joint_names, q_start):
            self.get_logger().info(
                f'[DEBUG] joint={name}, '
                f'angle={math.degrees(angle):.2f} deg'
            )

        # RobotStateを作成
        state = RobotState(robot_model)

        state.set_joint_group_positions(
            self.p['arm_group'],
            q_start,
        )
        state.update()

        # 振り始めの関節角度を表示
        self.get_logger().info(
            f'[DEBUG] swing start joint angles={q_start}'
        )

        # エンドエフェクタの位置を取得
        tf = state.get_global_link_transform(self.p['ee_link'])

        self.get_logger().info(
            f'[DEBUG] swing start EE position: '
            f'x={tf[0, 3]:.4f}, '
            f'y={tf[1, 3]:.4f}, '
            f'z={tf[2, 3]:.4f}'
        )

        # MoveItで振り始めの姿勢へ移動
        self.arm.set_start_state_to_current_state()
        self.arm.set_goal_state(robot_state=state)

        self.run_free('投球の振り始めの姿勢への移動')


    def execute_throw(self, goal_handle):
        goal = goal_handle.request
        ball = goal.ball.position

        result = ThrowBall.Result()

        stage = self.stage_reporter(
            goal_handle,
            ThrowBall.Feedback,
        )

        if goal.aim:
            error = self.choose_aim(goal, result)

            if error:
                result.success = False
                result.message = error
                goal_handle.abort()
                return result

        else:
            if goal.style == ThrowBall.Goal.STYLE_AUTO:
                result.success = False
                result.message = (
                    'STYLE_AUTO は aim: true のときだけ使えます'
                )
                goal_handle.abort()
                return result

            result.style = goal.style
            result.direction = goal.direction
            result.swing_speed = goal.swing_speed
            result.release_position = goal.release_position
            result.expected_spread = 0.0

        direction = result.direction
        speed = result.swing_speed
        release_position = result.release_position

        underhand = (
            result.style == ThrowBall.Goal.STYLE_UNDERHAND
        )

        self.get_logger().info(
            f'投球条件: direction={direction:.3f} rad, '
            f'speed={speed:.3f} m/s, '
            f'release_position={release_position:.3f} m, '
            f'style={"underhand" if underhand else "overhand"}'
        )

        names, diameter = self.add_obstacles(
            goal.ball,
            list(goal.obstacles),
        )

        try:
            stage('check')

            if not math.isfinite(float(speed)) or speed <= 0.0:
                raise MotionError(
                    'swing_speed は有限の0より大きい値にしてください'
                )

            if (
                not math.isfinite(float(release_position))
                or release_position <= 0.0
            ):
                raise MotionError(
                    'release_position は有限の0より大きい値にしてください'
                )

            self.set_ball(
                MOVING_BALL,
                None,
                0.0,
                add=False,
            )

            fingers = (
                self.p['gripper_open'],
                self.p['gripper_holding'],
            )

            pick_yaw = self.find_free_yaw(
                [
                    (
                        (ball.x, ball.y),
                        self.gripper_base_z(
                            ball.z,
                            diameter,
                        ),
                        finger,
                    )
                    for finger in fingers
                ],
                DEFAULT_YAW_DEG,
                '投球ボールをつかむ場所',
            )

            if pick_yaw != DEFAULT_YAW_DEG:
                self.get_logger().warning(
                    'ボールをつかむ向きが既定の -90 度から変わりました。'
                    '投球テーブルの測定時と条件が変わる可能性があります。'
                )

            self.set_ball(
                MOVING_BALL,
                ball,
                diameter,
            )

            # ボールを実際につかむ.
            self.pick_up(
                stage,
                ball,
                diameter,
                pick_yaw,
            )

            stage('plan_swing')

            plan = plan_swing(
                release_position=float(release_position),
                speed=float(speed),
                margin_before=0.1,
                margin_after=0.15,
            )

            if not plan.points:
                raise MotionError(
                    'plan_swing が投球軌道 points を返しませんでした'
                )

            # send_swing が使う7要素の軌道点と時刻を検証する.
            previous_time = -math.inf
            for index, point in enumerate(plan.points):
                if len(point) != 7:
                    raise MotionError(
                        f'plan_swing の points[{index}] は7要素ではありません: '
                        f'{len(point)} 要素'
                    )

                values = np.asarray(point, dtype=float)
                if not np.all(np.isfinite(values)):
                    raise MotionError(
                        f'plan_swing の points[{index}] に有限でない値があります'
                    )

                point_time = float(point[0])
                if point_time < 0.0 or point_time <= previous_time:
                    raise MotionError(
                        f'plan_swing の points[{index}] の時刻が昇順ではありません'
                    )
                previous_time = point_time

            if not math.isfinite(float(plan.release_time)):
                raise MotionError('plan.release_time が有限値ではありません')

            if not (
                float(plan.points[0][0])
                <= float(plan.release_time)
                <= float(plan.points[-1][0])
            ):
                raise MotionError(
                    'plan.release_time が軌道 points の時間範囲外です'
                )

            # 全軌道点の関節可動範囲を確認する.
            self.check_swing_joint_limits(direction, plan)

            # リリース時刻に最も近い軌道点から着地点を予測する.
            release_point = min(
                plan.points,
                key=lambda point: abs(
                    float(point[0]) - float(plan.release_time)
                ),
            )
            predicted = self.predict_throw(direction, release_point)

            if (
                predicted is None
                or len(predicted) < 2
                or not np.all(
                    np.isfinite(np.asarray(predicted[:2], dtype=float))
                )
            ):
                raise MotionError(
                    '投球の予測着地点が有限値ではありません'
                )

            self.get_logger().info(
                f'予測着地点 predicted={predicted!r}'
            )

            # plan_swing が計算した最初の姿勢へ移動.
            stage('windup')

            self.move_to_swing_start(
                direction,
                plan,
            )

            stage('swing')

            start, sent = self.send_swing(
                direction,
                plan,
            )

            # コントローラが軌道を受け付けたことを確認してから
            # リリース時刻を待つ.
            while not sent.done():
                if goal_handle.is_cancel_requested:
                    raise MotionError('投球がキャンセルされました')
                time.sleep(0.01)

            arm_handle = sent.result()
            if arm_handle is None or not arm_handle.accepted:
                raise MotionError(
                    '振りの軌道をコントローラが受け付けませんでした'
                )

            arm_result_future = arm_handle.get_result_async()

            # 指を開くタイミング.
            open_lead = goal.release_lead

            if underhand:
                open_lead += self.p['underhand_open_lead']

            release_at = (
                start
                + plan.release_time
                - open_lead
            )

            while self.now_s() < release_at:
                if goal_handle.is_cancel_requested:
                    raise MotionError('投球がキャンセルされました')

                time.sleep(0.001)

            # 指を開く指令を出す.
            gripper_future = self.open_gripper_now()
            commanded = self.now_s()

            # ボールを手から外す.
            self.attach_ball(
                MOVING_BALL,
                None,
                0.0,
                attach=False,
            )

            # アーム軌道の実行結果を待つ.
            while not arm_result_future.done():
                if goal_handle.is_cancel_requested:
                    raise MotionError('投球がキャンセルされました')

                time.sleep(0.01)

            arm_result = arm_result_future.result()

            if arm_result is None:
                raise MotionError(
                    'アーム軌道の実行結果を取得できませんでした'
                )

            if arm_result.status != 4:
                raise MotionError(
                    f'アーム軌道の実行に失敗しました: status={arm_result.status}'
                )

            # グリッパーのゴール受付を確認する.
            while not gripper_future.done():
                if goal_handle.is_cancel_requested:
                    raise MotionError('投球がキャンセルされました')
                time.sleep(0.01)

            gripper_handle = gripper_future.result()
            if gripper_handle is None or not gripper_handle.accepted:
                raise MotionError(
                    'グリッパーを開く指令を受け付けませんでした'
                )

            gripper_result_future = gripper_handle.get_result_async()
            while not gripper_result_future.done():
                if goal_handle.is_cancel_requested:
                    raise MotionError('投球がキャンセルされました')
                time.sleep(0.01)

            gripper_result = gripper_result_future.result()
            if gripper_result is None or gripper_result.status != 4:
                raise MotionError(
                    'グリッパーを開く動作に失敗しました'
                )

            time.sleep(0.3)

            result.actual_release_position = (
                self.measured_release_position(commanded)
            )

            result.predicted_landing.x = float(predicted[0])
            result.predicted_landing.y = float(predicted[1])
            result.predicted_landing.z = diameter / 2

            if self.p['return_home']:
                stage('home')
                self.move_home()

        except Exception as e:
            return self.finish_with_error(
                goal_handle,
                result,
                e,
                names,
                preserve_held_ball=True,
            )

        self.clear_balls(names)

        result.success = True

        result.message = (
            f'投げました。予測着地点: '
            f'({predicted[0]:.3f}, {predicted[1]:.3f}), '
            f'実測リリース位置: '
            f'{result.actual_release_position:.3f} m'
        )

        self.get_logger().info(result.message)

        goal_handle.succeed()
        return result


def main():
    rclpy.init()

    node = MoveBallServer()

    executor = MultiThreadedExecutor()
    executor.add_node(node)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()