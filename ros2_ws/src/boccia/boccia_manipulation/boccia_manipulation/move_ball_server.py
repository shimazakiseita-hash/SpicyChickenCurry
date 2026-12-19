"""ボールをつかんで目標位置へ置く・押し出すアクションサーバ (MoveIt / moveit_py を使う).

アクション: /boccia/move_ball (boccia_interfaces/action/MoveBall)

動作の流れ (MODE_PLACE):
  check     : 動き出す前に、つかむ・置く (・押す) ときの手が他のボールなどに当たらない
              手首の向きを決める. 見つからなければ何もせずに中止する
  approach  : グリッパーを開き、ボールの真上 (approach_height) へ移動      … 自由な移動
  grasp     : 真下へ下ろして (grasp_height) グリッパーを閉じる             … 短い移動
  lift      : 真上へ持ち上げる (lift_height)                               … 短い移動
  transport : 目標位置の真上へ移動                                         … 自由な移動
  release   : 下ろしてグリッパーを開く                                     … 短い移動
  retreat   : 真上へ逃げて、home 姿勢に戻る                                 … 短い移動 + 自由な移動

自由な移動: OMPL で、障害物 (台) を避ける経路を探す.
短い移動:   目標の手先姿勢になる関節角を「今の関節角」から少しずつ探し (solve_ik_near)、
            Pilz PTP で各関節をまっすぐ動かす. 近い関節角どうしなので、手先はほぼ直線に動く.
            手先が真下を向く姿勢は特異姿勢 (手首の軸がそろう) に近く、普通の逆運動学や
            Pilz LIN だと遠い関節角に飛んで失敗することがあるため、この方法にしている.

MODE_PUSH は、目標の push_distance 手前にボールを置いたあと (place と同じ動作)、
グリッパーを閉じてボールの後ろ (push_standoff) に手を下ろし、目標方向へ直線で押し出す.
押す向きは「ロボットの根元 → 目標」の向き (ロボットから遠ざかる向き).

他のボール (goal.obstacles) は MoveIt に球の障害物として教える. 動かすボールは、つかむまでは
障害物、つかんでから離すまでは「手に付いた物」として扱う (運ぶ途中のボールも他に当てない).

アクション /boccia/throw_ball (ThrowBall) は投球. aim: true なら、落としたい位置 (target) から
実測の表 (config/throw_table.yaml) で投げ方を決める (計算は targeting.py).

サービス /boccia/look は、手首のカメラでボールを見に行く. 見る姿勢 (look_joints) を順に回って止まり、
/boccia/balls の検出結果を集めてまとめ (look.py)、/boccia/seen_balls に出してから home に戻る.

ボールの位置 (goal.ball.position) は planning_frame (base_link) の座標で渡すこと.
目標 (goal.target) は goal.target_frame の座標 (空なら planning_frame).

起動には MoveIt の設定 (robot_description など) が必要なので、
boccia_bringup/launch/manipulation.launch.py から起動すること.
"""

import collections
import copy
import math
import os
import threading
import time
from contextlib import contextmanager

import numpy as np
import rclpy
import yaml
from action_msgs.msg import GoalStatus
from ament_index_python.packages import get_package_share_directory
from boccia_interfaces.action import MoveBall, ThrowBall
from boccia_interfaces.msg import Ball, BallArray
from builtin_interfaces.msg import Duration
from control_msgs.action import FollowJointTrajectory, ParallelGripperCommand
from geometry_msgs.msg import Point, PointStamped, PoseStamped
from moveit.core.collision_detection import CollisionRequest, CollisionResult
from moveit.core.planning_scene import PlanningScene
from moveit.core.robot_state import RobotState
from moveit.planning import MoveItPy, PlanRequestParameters
from moveit_msgs.msg import AttachedCollisionObject, CollisionObject
from rclpy.action import ActionClient, ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile
from rclpy.time import Time
from scipy.optimize import brentq
from scipy.spatial.transform import Rotation
from sensor_msgs.msg import JointState
from std_srvs.srv import Trigger
from shape_msgs.msg import SolidPrimitive
from tf2_geometry_msgs import do_transform_point
from tf2_ros import Buffer, TransformListener
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

from boccia_manipulation import targeting
from boccia_manipulation.look import Seen, merge_sightings
from boccia_manipulation.throw_math import (ELBOW_JOINT, GRAVITY, PAN_JOINT, TILT_JOINT, ThrowStyle,
                                            SwingPlan, plan_swing, predict_landing, throw_joint_angles)

# グリッパーを真下に向ける姿勢 (roll, pitch) [deg]. yaw (真下を向いたままの回転) は場面ごとに選ぶ.
# 指は gripper_base_link の x 軸方向に開くので、yaw [deg] のとき指が開く向きは
# base_link で (cos yaw, sin yaw). 既定の -90° は crane_x7_examples_py の pick_and_place と同じ
DOWNWARD_ROLL_PITCH_DEG = (-180.0, 0.0)
DEFAULT_YAW_DEG = -90.0
# look_joints の 7 個の角度の順番 (根元から手先へ)
LOOK_JOINT_ORDER = ['crane_x7_shoulder_fixed_part_pan_joint',
                    'crane_x7_shoulder_revolute_part_tilt_joint',
                    'crane_x7_upper_arm_revolute_part_twist_joint',
                    'crane_x7_upper_arm_revolute_part_rotate_joint',
                    'crane_x7_lower_arm_fixed_part_joint',
                    'crane_x7_lower_arm_revolute_part_joint',
                    'crane_x7_wrist_joint']
# 手首の向きを決めるとき、これより遠いボールは気にしない [m]
YAW_SEARCH_RADIUS = 0.12
# MoveIt に教えるボールの球を、本物よりこれだけ大きくする [m] (余裕)
BALL_COLLISION_MARGIN = 0.005
# 手首の向きの候補を、最初に選んだ向きからこの刻みで試す [deg]
YAW_SEARCH_STEP_DEG = 15.0
# グリッパーの中で、運ぶボールに触れてよいリンク
GRIPPER_LINKS = ['crane_x7_gripper_base_link', 'crane_x7_gripper_finger_a_link',
                 'crane_x7_gripper_finger_b_link']
# 動かす (つかむ・投げる) ボールの、MoveIt での名前
MOVING_BALL = 'boccia_moving_ball'
FINGER_JOINT = 'crane_x7_gripper_finger_a_joint'
# 「短い移動」で許す関節角の変化の最大値 [rad]. これより大きいと別の姿勢に飛んだとみなす
MAX_SHORT_MOVE_JOINT_CHANGE = 0.8
# solve_ik_near の設定: 繰り返し回数、許容誤差 [m] [rad]、1 回の最大の動き、減衰
IK_MAX_ITERATIONS = 300
IK_POS_TOLERANCE = 0.0005
IK_ROT_TOLERANCE = 0.005
IK_MAX_STEP = 0.02
IK_DAMPING = 0.05
# 関節の可動範囲の端から、これだけ内側までしか使わない [rad]
JOINT_LIMIT_MARGIN = 0.02
# 閉じた指先は手先リンクから最大 84 mm 下に出る
FINGER_TIP_DEPTH = 0.084


class MotionError(Exception):
    """計画または実行に失敗した."""


def check_swing_result(done):
    """振りの結果が届いていれば、最後まで終わったか確かめる."""
    if done.done():
        response = done.result()
        code = response.result.error_code
        if (response.status != GoalStatus.STATUS_SUCCEEDED
                or code != FollowJointTrajectory.Result.SUCCESSFUL):
            raise MotionError(f'振りが最後まで終わりませんでした (error_code {code})')


def check_gripper_open(response, angle):
    """指を開く指令の結果と、実際に開いたときの角度を確かめる."""
    if response.status != GoalStatus.STATUS_SUCCEEDED or not response.result.reached_goal:
        raise MotionError('指を開く指令が最後まで終わりませんでした')
    if not math.isfinite(angle):
        raise MotionError('指が開いたか確認できません')


def wait_until_done(future, deadline):
    while not future.done() and time.monotonic() < deadline:
        time.sleep(0.001)
    return future.done()


def plan_pendulum(speed, release_tilt, ready_tilt, takeback, accel):
    """肩を引いた位置から加速し、離す角度から減速して止める."""
    if not all(math.isfinite(v) for v in (speed, release_tilt, ready_tilt, takeback, accel)):
        raise MotionError('振り子投げの角度と速さは有限の値にしてください')
    if min(speed, takeback, accel) <= 0.0:
        raise MotionError('振る速さ・引く量・加速度は正の値にしてください')

    start = ready_tilt - takeback
    t_acc = speed / accel
    d_acc = speed * t_acc / 2
    cruise = release_tilt - start - d_acc
    if cruise < 0.0 or release_tilt >= ready_tilt:
        raise MotionError('引いた位置と構えの間で離してください (加速する距離も必要です)')
    release_time = t_acc + cruise / speed
    end = release_tilt + d_acc
    points = [(0.0, start, 0.0), (t_acc, start + d_acc, speed)]
    if cruise > 0.0:
        points.append((release_time, release_tilt, speed))
    points.append((release_time + t_acc, end, 0.0))
    return SwingPlan(points, release_time, start, end)


def sidearm_release_pan(direction):
    """反時計回りの接線は、腕の向きから 90 度先."""
    return math.remainder(direction - math.pi / 2, math.tau)


def plan_sidearm(speed, direction, windup, accel, stop, pan_min, pan_max, pan_speed):
    """根元だけを加速し、接線が狙いを向いたところで離して減速する."""
    if not all(math.isfinite(v) for v in (speed, direction, windup, accel, stop)):
        raise MotionError('サイドスローの向き・速さ・振りの設定は有限の値にしてください')
    if min(speed, windup, accel, stop) <= 0.0 or speed > pan_speed:
        raise MotionError('サイドスローの速さ・引く量・加速度・止まる距離を確かめてください')

    release = sidearm_release_pan(direction)
    start = max(pan_min, release - windup)
    t_acc = speed / accel
    d_acc = speed * t_acc / 2
    cruise = release - start - d_acc
    if cruise < -1e-12:
        raise MotionError('サイドスローで加速する角度が足りません')
    d_stop = min(stop, d_acc)
    end = release + d_stop
    if end > pan_max:
        raise MotionError('サイドスローの振り終わりが根元の可動範囲を超えます')
    release_time = t_acc + max(cruise, 0.0) / speed
    points = [(0.0, start, 0.0)]
    if cruise > 1e-12:
        points.append((t_acc, start + d_acc, speed))
    points.extend([(release_time, release, speed),
                   (release_time + 2 * d_stop / speed, end, 0.0)])
    return SwingPlan(points, release_time, start, end)


def sidearm_release(radius, height, direction, speed):
    """離す位置と速度 (base_link). 水平な円の半径と接線は直角."""
    x, y = math.cos(direction), math.sin(direction)
    return np.array([radius * y, -radius * x, height]), radius * speed * np.array([x, y, 0.0])


def validate_pendulum(plan, ready_tilt, joint_angles, lower, upper, speed_limits, shoulder, collides):
    """肩だけが単調に動くので、端の関節角と最大速度を確かめ、振る範囲を細かく調べる."""
    first = min(ready_tilt, plan.start_tilt)
    last = max(ready_tilt, plan.end_tilt)
    for tilt in (first, last):
        q = joint_angles(tilt)
        if not np.all(np.isfinite(q) & (q >= lower) & (q <= upper)):
            raise MotionError('振り子投げで関節が可動範囲を超えます')
    if max(abs(vel) for _, _, vel in plan.points) > speed_limits[shoulder]:
        raise MotionError('振り子投げで肩の速さが限界を超えます')

    # 指やボールの移動が約 1 mm 以下になる刻みで、机の角を通る場所も調べる
    for tilt in np.linspace(first, last, math.ceil((last - first) / 0.002) + 1):
        if collides(joint_angles(tilt)):
            raise MotionError(f'振り子投げの途中で机などに当たります (肩 {tilt:+.3f} rad)')


def ball_hits_table(center, radius, top, front_x):
    """ボールの中心と机の角 (x = front_x、上面の高さ top) の最短距離で確かめる."""
    x, _, z = center
    return math.hypot(max(x - front_x, 0.0), max(z - top, 0.0)) <= radius


def plan_roll(speed, accel, release_after):
    """送り出しの (時刻 [s], 距離 [m], 速さ [m/s]) と、離す時刻・距離を返す."""
    if not all(math.isfinite(v) and v > 0.0 for v in (speed, accel)):
        raise MotionError('転がす速さと加速度は正の値にしてください')
    if not math.isfinite(release_after) or release_after < 0.0:
        raise MotionError('一定の速さで進む距離は 0 以上にしてください')

    t_acc = speed / accel
    d_acc = speed * t_acc / 2
    t_cruise = release_after / speed
    release_time = t_acc + t_cruise
    release_distance = d_acc + release_after
    points = [(0.0, 0.0, 0.0)]
    # 加速・一定速・減速の境目を含め、各区間を 10 ms 以下に分ける
    phases = [(0.0, 0.0, 0.0, accel, t_acc),
              (t_acc, d_acc, speed, 0.0, t_cruise),
              (release_time, release_distance, speed, -accel, t_acc)]
    for t0, d0, v0, a, duration in phases:
        count = math.ceil(duration / 0.01)
        for i in range(1, count + 1):
            t = duration * (i / count)
            points.append((t0 + t, d0 + (v0 + a * t / 2) * t, v0 + a * t))
    points[-1] = (release_time + t_acc, release_distance + d_acc, 0.0)
    return points, release_time, release_distance


def normalize_yaw_deg(yaw):
    """指は左右対称なので yaw は 180° ごとに同じ. (-180, 0] にそろえる (既定の -90° に近い側)."""
    return (yaw % 180.0) - 180.0 if yaw % 180.0 != 0 else 0.0


def choose_yaw_deg(xy, obstacles):
    """xy の近くにあるボールに指が当たらないよう、指が開く向きを「一番近いボールの向き」と直角にする."""
    nearest, best = None, YAW_SEARCH_RADIUS
    for ball in obstacles:
        d = np.hypot(ball.position.x - xy[0], ball.position.y - xy[1])
        if d < best:
            nearest, best = ball, d
    if nearest is None:
        return DEFAULT_YAW_DEG
    angle = np.degrees(np.arctan2(nearest.position.y - xy[1], nearest.position.x - xy[0]))
    return normalize_yaw_deg(angle + 90.0)


class MoveBallServer(Node):

    def __init__(self):
        super().__init__('move_ball_server')
        defaults = [
            ('arm_group', 'arm'), ('gripper_group', 'gripper'),
            ('ee_link', 'crane_x7_gripper_base_link'), ('planning_frame', 'base_link'),
            ('approach_height', 0.13), ('grasp_height', 0.08), ('lift_height', 0.08),
            ('gripper_open', 0.9), ('gripper_close', 0.54), ('gripper_holding', 0.61),
            ('grasp_angle_tolerance', 0.06),
            ('release_clearance', -0.008),
            ('push_standoff', 0.02), ('push_distance', 0.05), ('push_height', 0.08),
            ('push_contact_offset', 0.048),
            ('velocity_scaling', 0.3), ('acceleration_scaling', 0.3),
            ('gripper_velocity_scaling', 0.1), ('push_velocity_scaling', 0.1),
            ('table_surface_z', 0.0),
            # 机の前の端と奥の端 (base_link の x) [m]. 2026-12-19: 根元を机の前の端から 25 cm 内側に固定した
            ('table_front_x', 0.25), ('table_back_x', -0.60), ('return_home', True), ('settle_time', 0.5),
            # 失敗したとき、ボールを離して home に戻るか (実機で手を離したくないときは false)
            ('recover_on_error', True),
            ('court_config', ''), ('keepout_height', 0.07),
            # 投球: 振りの角加速度 [rad/s^2]、振り始めの時刻をどれだけ先にするか [s]
            ('swing_accel', 5.0), ('swing_start_delay', 0.3),
            ('roll_start_reach', 0.20), ('roll_clearance', 0.01),
            ('roll_accel', 3.0), ('roll_release_after', 0.03),
            ('roll_settle_time', 0.5),
            # 投げるときの手首 [rad]. 手首を前に 90° 曲げて (throw_bend) 指先を投げる向きに向け、
            # 手のひらがボールを後ろから押すようにする. 指が上向きのままだとボールが手のひらに
            # 乗ったまま離れない. さらに 90° 回して (throw_wrist) 指が左右に開くようにする
            # (前後に開くと、前の指がボールの通り道をふさぐ)
            ('throw_bend', -1.55), ('throw_wrist', 1.5708), ('throw_elbow', -0.1),
            ('pendulum_ready_tilt', -1.12), ('pendulum_elbow', -2.0),
            ('pendulum_bend', 0.8), ('pendulum_wrist', 1.5708),
            ('pendulum_takeback', 0.40), ('pendulum_accel', 40.0),
            ('sidearm_height', 0.20), ('sidearm_windup', 1.4),
            ('sidearm_accel', 40.0), ('sidearm_stop', 0.6),
            # 下投げ: 肘を曲げて手を低くし、肩が前に倒れるのに合わせて肘を伸ばす
            # (肘 = underhand_elbow_ref + underhand_elbow_ratio × (underhand_tilt_ref - 肩))
            ('underhand_tilt_ref', 0.0), ('underhand_elbow_ref', -2.2),
            ('underhand_elbow_ratio', 2.0), ('underhand_bend', 1.5), ('underhand_wrist', 1.5708),
            # 下投げでは、指を開いてもボールは手のひらに押し付けられたまま (重力で) 離れず、
            # 手が減速し始めた瞬間に離れる. そこで減速を release_tilt ちょうどから始め、
            # 指はそれより underhand_open_lead [s] 前に開いておく
            ('underhand_open_lead', 0.1),
            # 狙って投げるときの表 (空なら throw_table.yaml. 相対パスなら boccia_manipulation/config から).
            # 投げるたびに読み直す
            ('throw_table', ''),
            # 手首のカメラで見に行く: アームの 7 関節の角度 [rad] を順に並べる (7 個ずつで 1 か所)
            ('look_joints', [0.0, 0.5, 0.0, -1.5, 0.0, -1.5, -1.5708,
                             -0.9, 0.5, 0.0, -1.5, 0.0, -1.5, -1.5708]),
            ('look_settle', 1.0),         # 見る姿勢に着いてから、揺れが収まるまで待つ時間 [s]
            ('look_duration', 1.0),       # 1 か所で検出結果を集める時間 [s]
            ('look_same_radius', 0.05),   # これより近い検出は同じボールとみなす [m]
            ('look_min_fraction', 0.5),   # 見つけた姿勢で、これ以上の割合の画像に写っていれば採用する
            # カメラで見た位置のずれの補正 [m] (実機: つかんで測る)
            ('look_bias_x', 0.0), ('look_bias_y', 0.0),
            ('swing_result_timeout', 10.0),    # 振りの結果を待つ時間 [s]
            ('gripper_result_timeout', 5.0),   # 指を開く指令の受付と結果を待つ時間 [s]
            ('arm_controller', '/crane_x7_arm_controller/follow_joint_trajectory'),
            ('gripper_controller', '/crane_x7_gripper_controller/gripper_cmd'),
        ]
        for name, default in defaults:
            self.declare_parameter(name, default)
        self.p = {name: self.get_parameter(name).value for name, _ in defaults}

        if not self.p['court_config']:
            raise RuntimeError('court_config パラメータに court.yaml のパスを指定してください')
        with open(self.p['court_config']) as f:
            self.court = yaml.safe_load(f)

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        self.moveit = MoveItPy(node_name='move_ball_moveit')
        self.arm = self.moveit.get_planning_component(self.p['arm_group'])
        self.gripper = self.moveit.get_planning_component(self.p['gripper_group'])
        # 逆運動学で関節の可動範囲を超えないように、範囲を控えておく (少し内側にする)
        bounds = self.moveit.get_robot_model().get_joint_model_group(
            self.p['arm_group']).active_joint_model_bounds
        self.joint_min = np.array([b[0].min_position for b in bounds])   # 本当の可動範囲
        self.joint_max = np.array([b[0].max_position for b in bounds])
        self.joint_speed = np.array([b[0].max_velocity if b[0].velocity_bounded else np.inf
                                     for b in bounds])
        self.joint_low = self.joint_min + JOINT_LIMIT_MARGIN
        self.joint_high = self.joint_max - JOINT_LIMIT_MARGIN
        self.yaw = DEFAULT_YAW_DEG   # 今の手首の向き [deg] (ee_pose / solve_ik_near が使う)
        self.attached = None         # 手に付けているボールの名前
        self.free_params = self.plan_params('ompl_rrtc')    # 自由な移動
        self.short_params = self.plan_params('pilz_ptp')    # 短い移動 (関節空間で直線)
        self.push_params = self.plan_params('pilz_ptp')     # 押し出し (速さを別に決める)
        self.push_params.max_velocity_scaling_factor = self.p['push_velocity_scaling']
        self.push_params.max_acceleration_scaling_factor = self.p['push_velocity_scaling']
        self.gripper_params = self.plan_params('ompl_rrtc')  # グリッパー (ゆっくり)
        self.gripper_params.max_velocity_scaling_factor = self.p['gripper_velocity_scaling']
        self.gripper_params.max_acceleration_scaling_factor = self.p['gripper_velocity_scaling']
        self.add_table_to_planning_scene()

        self.motion_lock = threading.Lock()
        self.active_motion = None
        group = ReentrantCallbackGroup()
        self.server = ActionServer(
            self, MoveBall, '/boccia/move_ball', self.execute,
            goal_callback=lambda _: self.accept_motion('MoveBall'),
            cancel_callback=lambda _: CancelResponse.ACCEPT, callback_group=group)
        self.throw_server = ActionServer(
            self, ThrowBall, '/boccia/throw_ball', self.execute_throw,
            goal_callback=lambda _: self.accept_motion('ThrowBall'),
            cancel_callback=lambda _: CancelResponse.ACCEPT, callback_group=group)
        # 投球の振りは、タイミングを決めるため MoveIt を通さずコントローラに直接送る
        self.arm_client = ActionClient(self, FollowJointTrajectory, self.p['arm_controller'],
                                       callback_group=group)
        self.gripper_client = ActionClient(self, ParallelGripperCommand,
                                           self.p['gripper_controller'], callback_group=group)
        self.joint_log = collections.deque(maxlen=2000)   # (時刻 [s], {関節名: 角度})
        self.joint_log_lock = threading.Lock()
        self.create_subscription(JointState, '/joint_states', self.on_joint_states, 50,
                                 callback_group=group)
        self.look_lock = threading.Lock()
        self.look_sightings = None        # 見に行っている間だけ、検出結果を入れるリスト
        self.look_pose_index = 0
        self.look_frames = {}             # {見る姿勢の番号: 受け取った画像の枚数}
        self.create_subscription(BallArray, '/boccia/balls', self.on_balls_for_look, 10,
                                 callback_group=group)
        # 最後に見た結果を、あとから購読したノードにも渡す
        self.seen_pub = self.create_publisher(
            BallArray, '/boccia/seen_balls',
            QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL))
        self.create_service(Trigger, '/boccia/look', self.on_look, callback_group=group)
        self.get_logger().info('MoveBall / ThrowBall アクションサーバを起動しました')

    # ---- MoveIt の準備 ----

    def plan_params(self, namespace):
        params = PlanRequestParameters(self.moveit, namespace)
        params.max_velocity_scaling_factor = self.p['velocity_scaling']
        params.max_acceleration_scaling_factor = self.p['acceleration_scaling']
        return params

    def set_box(self, name, center, size, add=True, scene=None):
        """MoveIt の planning scene に箱の障害物を置く (add=False なら取り除く)."""
        obj = CollisionObject()
        obj.id = name
        obj.header.frame_id = self.p['planning_frame']
        if add:
            obj.primitives.append(SolidPrimitive(type=SolidPrimitive.BOX, dimensions=list(size)))
            pose = PoseStamped().pose
            pose.position.x, pose.position.y, pose.position.z = center
            pose.orientation.w = 1.0
            obj.primitive_poses.append(pose)
            obj.operation = CollisionObject.ADD
        else:
            obj.operation = CollisionObject.REMOVE
        if scene is not None:
            scene.apply_collision_object(obj)
            return
        with self.moveit.get_planning_scene_monitor().read_write() as scene:
            scene.apply_collision_object(obj)
            scene.current_state.update()

    def add_table_to_planning_scene(self):
        """台の上面を障害物として MoveIt に教える (台を突き抜ける計画をさせない)."""
        # 上面を table_surface_z より少し下にする. ロボットの根元と重なって「衝突中」にならないように、
        # また置くときにボールを台に押し付ける (release_clearance) 分、手に付けたボールがめり込めるように
        top = self.p['table_surface_z'] - 0.015
        bottom = self.court['court']['surface_z']
        height = max(top - bottom, 0.1)
        front, back = self.p['table_front_x'], self.p['table_back_x']
        self.set_box('boccia_table', ((front + back) / 2, 0.0, top - height / 2), (front - back, 1.20, height))

    def set_court_keepout(self, add):
        """コートの上の低い空間 (ボールがある高さ) を立ち入り禁止にする / 解除する.

        MoveIt はボールの位置を知らないので、自由な移動 (OMPL) の経路がボールの上を低く通ると
        ボールを弾いてしまう. 自由な移動のときだけこの箱を置き、ボールの上を高く通らせる.
        """
        c = self.court['court']
        if c['yaw'] != 0.0:
            raise MotionError('court.yaml の yaw が 0 以外の場合はまだ対応していません')
        # 床のコートでは、机の前から床までの空間を空けておく.
        if c['surface_z'] < self.p['table_surface_z']:
            return
        h = self.p['keepout_height']
        center = (c['origin']['x'] + c['length'] / 2, c['origin']['y'] + c['width'] / 2,
                  c['surface_z'] + h / 2)
        self.set_box('boccia_court_keepout', center, (c['length'], c['width'], h), add)

    def set_ball(self, name, position, diameter, add=True):
        """ボールを球の障害物として MoveIt に教える (add=False なら取り除く)."""
        obj = CollisionObject()
        obj.id = name
        obj.header.frame_id = self.p['planning_frame']
        if add:
            radius = diameter / 2 + BALL_COLLISION_MARGIN
            obj.primitives.append(SolidPrimitive(type=SolidPrimitive.SPHERE, dimensions=[radius]))
            pose = PoseStamped().pose
            pose.position.x, pose.position.y, pose.position.z = position.x, position.y, position.z
            pose.orientation.w = 1.0
            obj.primitive_poses.append(pose)
            obj.operation = CollisionObject.ADD
        else:
            obj.operation = CollisionObject.REMOVE
        with self.moveit.get_planning_scene_monitor().read_write() as scene:
            scene.apply_collision_object(obj)
            scene.current_state.update()

    def attach_ball(self, name, position, diameter, attach=True):
        """つかんだボールを手に付いた物として扱う (運ぶ途中で他のボールに当てないため)."""
        aco = AttachedCollisionObject()
        aco.link_name = self.p['ee_link']
        aco.touch_links = GRIPPER_LINKS
        aco.object.id = name
        aco.object.header.frame_id = self.p['planning_frame']
        if attach:
            # 運ぶボールは台に接したままつかむので、余裕を付けると「台に当たっている」扱いになる.
            # 本物の大きさにする
            radius = diameter / 2
            aco.object.primitives.append(
                SolidPrimitive(type=SolidPrimitive.SPHERE, dimensions=[radius]))
            pose = PoseStamped().pose
            pose.position.x, pose.position.y, pose.position.z = position.x, position.y, position.z
            pose.orientation.w = 1.0
            aco.object.primitive_poses.append(pose)
            aco.object.operation = CollisionObject.ADD
        else:
            aco.object.operation = CollisionObject.REMOVE
        with self.moveit.get_planning_scene_monitor().read_write() as scene:
            scene.process_attached_collision_object(aco)
            scene.current_state.update()
        self.attached = name if attach else None
        if not attach:
            # 手から外すと、MoveIt はその物を「置いた場所にある障害物」として残すので、それも消す
            # (残すと、ボールを離した直後の指が「ボールに当たっている」扱いになって動けない)
            self.set_ball(name, None, 0.0, add=False)

    def clear_balls(self, names):
        if self.attached is not None:
            self.attach_ball(self.attached, None, 0.0, attach=False)
        for name in names:
            self.set_ball(name, None, 0.0, add=False)

    # ---- 動作の部品 ----

    def hand_rotation(self):
        return Rotation.from_euler('xyz', (*DOWNWARD_ROLL_PITCH_DEG, self.yaw), degrees=True)

    def ee_pose(self, x, y, z):
        pose = PoseStamped()
        pose.header.frame_id = self.p['planning_frame']
        pose.pose.position.x, pose.pose.position.y, pose.pose.position.z = x, y, z
        q = self.hand_rotation().as_quat()
        pose.pose.orientation.x, pose.pose.orientation.y = q[0], q[1]
        pose.pose.orientation.z, pose.pose.orientation.w = q[2], q[3]
        return pose

    def run(self, component, params, what, group):
        result = component.plan(single_plan_parameters=params)
        if not result:
            raise MotionError(f'{what} の計画に失敗しました')
        # Pilz などは経路の途中の衝突を確かめないことがあるので、実行前に経路上の姿勢を全部確かめる
        # (scene.is_path_valid は moveit_py の型の都合で使えないので、1 つずつ is_state_colliding で見る)
        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            for state, _time in result.trajectory:   # (姿勢, 時刻) の組
                if scene.is_state_colliding(robot_state=state, joint_model_group_name=group,
                                            verbose=True):
                    raise MotionError(f'{what} の経路が他のボールなどに当たるので中止しました')
        if not self.moveit.execute(result.trajectory, controllers=[]):
            raise MotionError(f'{what} の実行に失敗しました')
        # 実機は動作が終わってもしばらく動いている (目標に追いつく、ボールを離すと軽くなって戻る).
        # すぐ次を計画すると、開始姿勢がずれて MoveIt に断られる
        time.sleep(self.p['settle_time'])

    def move_hand(self, x, y, z, short, what, params=None):
        self.arm.set_start_state_to_current_state()
        pose = self.ee_pose(x, y, z)
        if not short:
            self.arm.set_goal_state(pose_stamped_msg=pose, pose_link=self.p['ee_link'])
            self.run_free(what)
            return

        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            start = np.asarray(scene.current_state.get_joint_group_positions(self.p['arm_group']))
        state = RobotState(self.moveit.get_robot_model())
        goal = self.solve_ik_near(state, start, np.array([x, y, z]))
        if goal is None:
            # 今の姿勢の近くで解けないときは、自由な移動 (OMPL) で計画し直す
            self.get_logger().warning(f'{what}: 近くの関節角が見つからないので、自由な移動で計画します')
            self.arm.set_goal_state(pose_stamped_msg=pose, pose_link=self.p['ee_link'])
            self.run_free(what)
            return
        jump = float(np.max(np.abs(goal - start)))
        if jump > MAX_SHORT_MOVE_JOINT_CHANGE:
            raise MotionError(f'{what} で関節が大きく動きすぎます ({jump:.2f} rad)')
        self.arm.set_goal_state(robot_state=state)
        self.run(self.arm, params or self.short_params, what, self.p['arm_group'])

    def solve_ik_near(self, state, start, target_pos, pos_tolerance=IK_POS_TOLERANCE):
        """手先を target_pos・真下向きにする関節角を、start から少しずつ動かして探す.

        減衰最小二乗法 (dq = J^T (J J^T + λ^2 I)^-1 e) を繰り返す. 関節角の変化が最小になる
        向きに動くので、今の姿勢に近い解が見つかる. 見つかれば state をその関節角にして返す.
        """
        group, ee = self.p['arm_group'], self.p['ee_link']
        target_rot = self.hand_rotation()
        q = start.copy()
        for _ in range(IK_MAX_ITERATIONS):
            state.set_joint_group_positions(group, q)
            state.update()
            tf = state.get_global_link_transform(ee)
            pos_err = target_pos - tf[:3, 3]
            rot_err = (target_rot * Rotation.from_matrix(tf[:3, :3]).inv()).as_rotvec()
            if np.linalg.norm(pos_err) < pos_tolerance and np.linalg.norm(rot_err) < IK_ROT_TOLERANCE:
                return q
            err = np.concatenate([pos_err, rot_err])
            err *= min(1.0, IK_MAX_STEP / np.linalg.norm(err))   # 1 回に大きく動きすぎない
            jac = state.get_jacobian(group, np.zeros(3))          # 6 x 7 (上 3 行が並進、下 3 行が回転)
            q = q + jac.T @ np.linalg.solve(jac @ jac.T + IK_DAMPING**2 * np.eye(6), err)
            q = np.clip(q, self.joint_low, self.joint_high)
        return None

    def hand_collides(self, xy, z, yaw, finger_angle):
        """手を (xy, z)・向き yaw に置き、指を finger_angle にしたとき、何かに当たるか (動かさずに確かめる)."""
        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            start = np.asarray(scene.current_state.get_joint_group_positions(self.p['arm_group']))
        state = RobotState(self.moveit.get_robot_model())
        saved, self.yaw = self.yaw, yaw
        try:
            q = self.solve_ik_near(state, start, np.array([xy[0], xy[1], z]))
        finally:
            self.yaw = saved
        if q is None:
            return True   # その姿勢にできない
        state.set_joint_group_positions(self.p['gripper_group'], [finger_angle])
        state.update()
        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            return any(scene.is_state_colliding(robot_state=state, joint_model_group_name=g,
                                                verbose=False)
                       for g in (self.p['arm_group'], self.p['gripper_group']))

    def find_free_yaw(self, checks, preferred, what):
        """checks = [(xy, z, 指の角度), ...] のどれでも何にも当たらない手首の向きを、preferred に近い順に探す."""
        offsets = [0.0]
        for k in range(1, int(90 / YAW_SEARCH_STEP_DEG) + 1):
            offsets += [k * YAW_SEARCH_STEP_DEG, -k * YAW_SEARCH_STEP_DEG]
        for offset in offsets:
            yaw = normalize_yaw_deg(preferred + offset)
            if not any(self.hand_collides(xy, z, yaw, finger) for xy, z, finger in checks):
                return yaw
        raise MotionError(f'{what}: どの手首の向きでも指が他のボールなどに当たるので中止しました')

    def run_free(self, what):
        """自由な移動 (OMPL). コートの上の低い空間は通らない."""
        self.set_court_keepout(True)
        try:
            self.run(self.arm, self.free_params, what, self.p['arm_group'])
        finally:
            self.set_court_keepout(False)

    def move_home(self):
        self.arm.set_start_state_to_current_state()
        self.arm.set_goal_state(configuration_name='home')
        self.run_free('home への移動')

    def set_gripper(self, angle, what):
        self.gripper.set_start_state_to_current_state()
        state = RobotState(self.moveit.get_robot_model())
        state.set_joint_group_positions(self.p['gripper_group'], [angle])
        self.gripper.set_goal_state(robot_state=state)
        self.run(self.gripper, self.gripper_params, what, self.p['gripper_group'])

    def grasp_ball(self):
        """グリッパーを閉じてボールを握る. 握れたかどうかは、指が止まった角度で決める.

        指がボールに当たって止まると、グリッパーのコントローラは「止まった (stall)」として中止を返す
        (閉じる目標の角度まで行けないので). それでも閉じる向きの指令は残っていて、指はボールを握り続ける.
        そこでコントローラの結果ではなく、指が gripper_holding (握ったときの角度) の近くで止まったかを見る.
        それより深く閉じていたら、ボールを取り逃している.
        """
        try:
            self.set_gripper(self.p['gripper_close'], 'グリッパーを閉じる')
        except MotionError:
            pass   # 指がボールで止まると、ここに来る (下で角度を確かめる)
        time.sleep(0.3)   # 指の角度が新しくなるのを待つ
        # MoveIt が受け取っている今の関節角から読む (このノード自身の /joint_states の購読は、
        # Gazebo のカメラなどで重いときに、つながるのが遅れて空のことがあった)
        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            angle = float(scene.current_state.get_joint_group_positions(self.p['gripper_group'])[0])
        holding = self.p['gripper_holding']
        if not abs(angle - holding) <= self.p['grasp_angle_tolerance']:
            raise MotionError(f'ボールをつかめませんでした (指が {angle:.2f} rad で止まりました。'
                              f'握ったときは {holding:.2f} rad のはず)')

    def to_planning_frame(self, point: Point, frame: str) -> Point:
        if not frame or frame == self.p['planning_frame']:
            return point
        tf = self.tf_buffer.lookup_transform(self.p['planning_frame'], frame, Time())
        return do_transform_point(PointStamped(point=point), tf).point

    def on_joint_states(self, msg):
        stamp = Time.from_msg(msg.header.stamp).nanoseconds * 1e-9
        with self.joint_log_lock:
            self.joint_log.append((stamp, dict(zip(msg.name, msg.position))))

    def add_obstacles(self, goal_ball, obstacles):
        """他のボールと、これから動かすボールを障害物として MoveIt に教える. (名前の一覧, 直径) を返す."""
        diameter = goal_ball.diameter or self.court['ball']['diameter']
        names = [f'boccia_obstacle_{i}' for i in range(len(obstacles))]
        for name, other in zip(names, obstacles):
            self.set_ball(name, other.position, other.diameter or diameter)
        names.append(MOVING_BALL)
        self.set_ball(MOVING_BALL, goal_ball.position, diameter)
        return names, diameter

    def pick_up(self, stage, ball, diameter, pick_yaw):
        """ボールの真上から下りてつかみ、持ち上げる. つかんだボールは手に付いた物として扱う."""
        p = self.p
        stage('approach')
        self.yaw = pick_yaw
        self.set_gripper(p['gripper_open'], 'グリッパーを開く')
        self.move_hand(ball.x, ball.y, ball.z + p['approach_height'], False, 'ボールの上への移動')
        stage('grasp')
        self.set_ball(MOVING_BALL, None, 0.0, add=False)   # 指でつかむので、障害物から外す
        self.move_hand(ball.x, ball.y, ball.z + p['grasp_height'], True, 'つかむ高さへの下降')
        self.grasp_ball()
        self.attach_ball(MOVING_BALL, ball, diameter)       # ここからはボールを手に付いた物として扱う
        stage('lift')
        self.move_hand(ball.x, ball.y, ball.z + p['lift_height'] + p['grasp_height'], True, '持ち上げ')

    def finish_with_error(self, goal_handle, result, error, names, roll_retreat_z=None, recover=True):
        """失敗したときの後片付け. MotionError 以外 (想定外の例外) でも必ずアクションを終わらせる."""
        if roll_retreat_z is None or not recover or not self.p['recover_on_error']:
            self.clear_balls(names)
        if recover and self.p['recover_on_error']:
            # 手がボールを握ったまま途中で止まっていると、次の動作が始められないので、
            # ボールを離して home に戻る (できなくても、ここでは諦めてエラーだけ返す)
            try:
                if roll_retreat_z is not None:
                    time.sleep(self.p['roll_settle_time'])
                    if self.attached is not None:
                        self.attach_ball(self.attached, None, 0.0, attach=False)
                self.set_gripper(self.p['gripper_open'], '後片付け: グリッパーを開く')
                if roll_retreat_z is not None:
                    self.lift_after_roll(roll_retreat_z)
                    self.clear_balls(names)
                    roll_retreat_z = None
                self.move_home()
            except Exception as e:   # noqa: BLE001
                self.get_logger().error(f'後片付けにも失敗しました: {e}')
                if roll_retreat_z is not None:
                    self.clear_balls(names)
        if not isinstance(error, MotionError):
            self.get_logger().error(f'想定外のエラー: {error!r}')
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

    # ---- アクション ----

    def reserve_motion(self, name):
        with self.motion_lock:
            if self.active_motion is not None:
                return f'アームが動作中です ({self.active_motion})'
            self.active_motion = name
            return None

    def accept_motion(self, name):
        if self.reserve_motion(name) is not None:
            return GoalResponse.REJECT
        return GoalResponse.ACCEPT

    def release_motion(self):
        with self.motion_lock:
            self.active_motion = None

    def execute(self, goal_handle):
        try:
            return self.move_ball(goal_handle)
        finally:
            self.release_motion()

    def move_ball(self, goal_handle):
        goal = goal_handle.request
        push = goal.mode == MoveBall.Goal.MODE_PUSH
        ball = goal.ball.position
        target = self.to_planning_frame(goal.target, goal.target_frame)
        self.get_logger().info(
            f'要求: ボール({ball.x:.3f}, {ball.y:.3f}) → 目標({target.x:.3f}, {target.y:.3f}) '
            f'[{"push" if push else "place"}]')

        stage = self.stage_reporter(goal_handle, MoveBall.Feedback)
        p = self.p
        obstacles = list(goal.obstacles)
        # 押し出しのときは、目標の push_distance 手前 (ロボット側) にいったん置く
        push_dir = np.array([target.x, target.y])
        push_dir = push_dir / max(np.linalg.norm(push_dir), 1e-6)
        place_xy = np.array([target.x, target.y]) - (push_dir * p['push_distance'] if push else 0)
        place_z = ball.z   # ボールの中心の高さは置いても変わらない

        names, diameter = self.add_obstacles(goal.ball, obstacles)
        moving = MOVING_BALL

        result = MoveBall.Result()
        try:
            # 動き出す前に、つかむ・離す・押すときの手が何にも当たらない手首の向きを決めておく.
            # (途中で失敗すると、ボールを持ったまま止まってしまうため)
            # 向きの第一候補は、指が開く向きを近くのボールと直角にしたもの.
            # 押すときは押す向きと直角 (閉じた指の面で押す) で、向きは変えない
            stage('check')
            self.set_ball(moving, None, 0.0, add=False)
            # 指は「開いた状態」と「ボールを握った状態」で届く場所が違うので、両方確かめる
            fingers = (p['gripper_open'], p['gripper_holding'])
            pick_yaw = self.find_free_yaw(
                [((ball.x, ball.y), ball.z + p['grasp_height'], f) for f in fingers],
                choose_yaw_deg((ball.x, ball.y), obstacles), 'つかむ場所')
            place_yaw = self.find_free_yaw(
                [(place_xy, place_z + p['grasp_height'], f) for f in fingers],
                choose_yaw_deg(place_xy, obstacles), '置く場所')
            push_yaw = normalize_yaw_deg(np.degrees(np.arctan2(push_dir[1], push_dir[0])) + 90.0)
            if push:
                offset = p['push_contact_offset']
                behind = place_xy - push_dir * (offset + p['push_standoff'])
                front = np.array([target.x, target.y]) - push_dir * offset
                z = place_z + p['push_height']
                for xy in (behind, (behind + front) / 2, front):
                    if self.hand_collides(xy, z, push_yaw, 0.0):
                        raise MotionError('押し出す道筋で手が他のボールなどに当たるので中止しました')
            self.set_ball(moving, ball, diameter)

            self.pick_up(stage, ball, diameter, pick_yaw)
            stage('transport')
            self.yaw = place_yaw
            self.move_hand(*place_xy, place_z + p['lift_height'] + p['grasp_height'], False,
                           '目標の上への移動')
            stage('release')
            self.move_hand(*place_xy, place_z + p['release_clearance'] + p['grasp_height'], True,
                           '置く高さへの下降')
            self.attach_ball(moving, None, 0.0, attach=False)
            # 速く開くと指がボールを弾くので、グリッパーだけゆっくり動かす (gripper_params)
            self.set_gripper(p['gripper_open'], 'グリッパーを開く')
            stage('retreat')
            self.move_hand(*place_xy, place_z + p['approach_height'], True, '真上への退避')

            if push:
                stage('push')
                # 押している間、ボールの中心は手 (gripper_base_link) より push_contact_offset だけ前にある.
                # 手を「目標 - その分」まで動かせば、ボールの中心が目標に来る
                self.yaw = push_yaw
                # 指を閉じると指先が下がるので、閉じるのは「立ち入り禁止の箱」を出入りしない短い移動の間だけ
                carry_z = place_z + p['lift_height'] + p['grasp_height']
                self.move_hand(*behind, carry_z, False, 'ボールの後ろの上への移動')
                self.set_gripper(0.0, 'グリッパーを閉じる (押し出し用)')
                self.move_hand(*behind, z, True, 'ボールの後ろへの下降')
                self.move_hand(*front, z, True, '押し出し', self.push_params)
                self.move_hand(*front, carry_z, True, '押し出し後の退避')

            if p['return_home']:
                stage('home')
                self.move_home()
        except Exception as e:
            return self.finish_with_error(goal_handle, result, e, names)

        self.clear_balls(names)
        result.success = True
        result.message = f'完了 ({"push" if push else "place"}, 目標との誤差は未計測)'
        goal_handle.succeed()
        return result

    # ---- 手首のカメラで見に行く ----

    def on_balls_for_look(self, msg: BallArray):
        with self.look_lock:
            if self.look_sightings is None:
                return
            i = self.look_pose_index
            self.look_frames[i] = self.look_frames.get(i, 0) + 1
            for b in msg.balls:
                self.look_sightings.append(Seen(b.type, b.position.x, b.position.y, b.position.z, i))

    def on_look(self, request, response):
        busy = self.reserve_motion('/boccia/look')
        if busy is not None:
            response.success = False
            response.message = busy
            return response
        try:
            return self.look(response)
        finally:
            self.release_motion()

    def look(self, response):
        p = self.p
        joints = p['look_joints']
        poses = [joints[i:i + 7] for i in range(0, len(joints), 7)]
        sightings = []
        with self.look_lock:
            self.look_frames = {}
        try:
            for i, q in enumerate(poses):
                self.get_logger().info(f'見る姿勢 {i + 1}/{len(poses)}')
                # MoveIt の関節の順番に頼らず、名前で対応づける
                angles = dict(zip(LOOK_JOINT_ORDER, q))
                names = self.moveit.get_robot_model().get_joint_model_group(
                    p['arm_group']).active_joint_model_names
                state = RobotState(self.moveit.get_robot_model())
                state.set_joint_group_positions(p['arm_group'], np.array([angles[n] for n in names]))
                state.update()
                self.arm.set_start_state_to_current_state()
                self.arm.set_goal_state(robot_state=state)
                self.run_free(f'見る姿勢 {i + 1} への移動')
                time.sleep(p['look_settle'])
                with self.look_lock:         # 止まってから撮った画像だけを集める
                    self.look_pose_index = i
                    self.look_sightings = sightings
                time.sleep(p['look_duration'])
                with self.look_lock:
                    self.look_sightings = None
            if p['return_home']:
                self.move_home()
        except Exception as e:   # noqa: BLE001
            with self.look_lock:
                self.look_sightings = None
            response.success = False
            response.message = f'見に行く途中で失敗しました: {e}'
            self.get_logger().error(response.message)
            return response
        with self.look_lock:
            frames = dict(self.look_frames)
            self.look_frames = {}
        report = []
        balls = merge_sightings(sightings, frames, p['look_same_radius'], p['look_min_fraction'], report)
        # 調整用: まとめた候補ごとに、写った割合と採ったかを出す (割合が低くて落ちたものが分かる)
        for kind, x, y, fraction, count, kept in sorted(report, key=lambda r: -r[3])[:12]:
            self.get_logger().info(f'  候補 種類 {kind} ({x:.2f}, {y:.2f}) 写った割合 {fraction:.2f} 件数 {count} '
                                   f'{"採用" if kept else "落とした"}')
        out = BallArray()
        out.header.stamp = self.get_clock().now().to_msg()
        out.header.frame_id = p['planning_frame']
        for s in balls:
            ball = Ball(type=s.kind, confidence=1.0)
            ball.position.x, ball.position.y, ball.position.z = (
                s.x + p['look_bias_x'], s.y + p['look_bias_y'], s.z)
            ball.diameter = self.court['ball']['diameter']
            out.balls.append(ball)
        self.seen_pub.publish(out)
        response.success = True
        response.message = f'{len(poses)} か所を見て、ボールを {len(balls)} 個見つけました (画像 {frames})'
        self.get_logger().info(response.message)
        return response

    # ---- 投球 ----

    def throw_style(self, style):
        p = self.p
        if style == ThrowBall.Goal.STYLE_UNDERHAND:
            return ThrowStyle(bend=p['underhand_bend'], wrist=p['underhand_wrist'],
                              elbow_ref=p['underhand_elbow_ref'], tilt_ref=p['underhand_tilt_ref'],
                              elbow_ratio=p['underhand_elbow_ratio'])
        if style == ThrowBall.Goal.STYLE_PENDULUM:
            return ThrowStyle(bend=p['pendulum_bend'], wrist=p['pendulum_wrist'],
                              elbow_ref=p['pendulum_elbow'])
        return ThrowStyle(bend=p['throw_bend'], wrist=p['throw_wrist'], elbow_ref=p['throw_elbow'])

    def arm_joints(self, direction, tilt, style=None):
        """投げる姿勢の関節角 (今の投げ方 self.style で、肩 = tilt のとき)."""
        names = self.moveit.get_robot_model().get_joint_model_group(
            self.p['arm_group']).active_joint_model_names
        angles = throw_joint_angles(style if style is not None else self.style, direction, tilt)
        return names, np.array([angles.get(n, 0.0) for n in names])

    def ball_center(self, direction, tilt, style=None):
        """投げる姿勢で握っているボールの中心の位置 (base_link). 指の向き (gripper の z 軸) に grasp_height 先."""
        _, q = self.arm_joints(direction, tilt, style)
        state = RobotState(self.moveit.get_robot_model())
        state.set_joint_group_positions(self.p['arm_group'], q)
        state.update()
        tf = state.get_global_link_transform(self.p['ee_link'])
        return tf[:3, 3] + tf[:3, :3] @ np.array([0.0, 0.0, self.p['grasp_height']])

    def sidearm_pose(self):
        """根元を 0 にして、肘を少し曲げ、手を水平にしたまま高さを合わせる."""
        p = self.p
        height = p['table_surface_z'] + p['sidearm_height']
        if not math.isfinite(height) or p['sidearm_height'] <= 0.0:
            raise MotionError('サイドスローの高さは正の値にしてください')
        elbow = -0.15

        def style_at(tilt):
            return ThrowStyle(bend=-math.pi / 2 - tilt - elbow, wrist=0.0, elbow_ref=elbow)

        def height_error(tilt):
            return self.ball_center(0.0, tilt, style_at(tilt))[2] - height

        names, _ = self.arm_joints(0.0, 0.0, style_at(0.0))
        try:
            tilt = brentq(height_error, self.joint_min[names.index(TILT_JOINT)], 0.0)
        except ValueError as e:
            raise MotionError('指定の高さでサイドスローの構えを作れません') from e
        style = style_at(tilt)
        _, q = self.arm_joints(0.0, tilt, style)
        if not np.all((q >= self.joint_min) & (q <= self.joint_max)):
            raise MotionError('サイドスローの構えで関節が可動範囲を超えます')
        radius = float(self.ball_center(0.0, tilt, style)[0])
        return style, tilt, radius, height

    def sidearm_plan(self, speed, direction, joint_names):
        pan = joint_names.index(PAN_JOINT)
        p = self.p
        return plan_sidearm(speed, direction, p['sidearm_windup'], p['sidearm_accel'],
                            p['sidearm_stop'], self.joint_min[pan], self.joint_max[pan],
                            self.joint_speed[pan])

    @contextmanager
    def swing_collision_checker(self, radius, obstacles=()):
        """アーム、指、手の中の球が机や他のボールに当たるか調べる."""
        p = self.p
        model = self.moveit.get_robot_model()
        group = p['arm_group']
        # 通常の計画では机の上面を 15 mm 下げている. 振りでは本当の高さで確かめる
        table_scene = PlanningScene(model)
        top = p['table_surface_z']
        height = max(top - self.court['court']['surface_z'], 0.1)   # 机の上面から床まで (court.yaml)
        front, back = p['table_front_x'], p['table_back_x']
        self.set_box('boccia_swing_table', ((front + back) / 2, 0.0, top - height / 2),
                     (front - back, 1.20, height), scene=table_scene)
        balls = [(np.array([b.position.x, b.position.y, b.position.z]),
                  (b.diameter or 2 * radius) / 2) for b in obstacles]
        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            state = copy.copy(scene.current_state)
            acm = scene.allowed_collision_matrix
            requests = [CollisionRequest() for _ in range(2)]
            for request, name in zip(requests, (group, p['gripper_group'])):
                request.joint_model_group_name = name

            def collides(q):
                state.set_joint_group_positions(group, q)
                for finger in (p['gripper_holding'], p['gripper_open']):
                    state.set_joint_group_positions(p['gripper_group'], [finger])
                    state.update()
                    for request in requests:
                        collision = CollisionResult()
                        table_scene.check_collision(request, collision, state, acm)
                        if collision.collision or scene.is_state_colliding(
                                robot_state=state, joint_model_group_name=request.joint_model_group_name):
                            return True
                tf = state.get_global_link_transform(p['ee_link'])
                center = tf[:3, 3] + tf[:3, 2] * p['grasp_height']
                clearance = radius + BALL_COLLISION_MARGIN
                return (ball_hits_table(center, clearance, top, p['table_front_x'])
                        or any(np.linalg.norm(center - other) <= clearance + other_radius
                               for other, other_radius in balls))

            yield collides

    def check_pendulum(self, direction, plan, radius):
        p = self.p
        joint_names, _ = self.arm_joints(direction, plan.start_tilt)
        with self.swing_collision_checker(radius) as collides:
            validate_pendulum(plan, p['pendulum_ready_tilt'], lambda tilt: self.arm_joints(direction, tilt)[1],
                              self.joint_min, self.joint_max, self.joint_speed,
                              joint_names.index(TILT_JOINT), collides)

    def predict_throw(self, direction, tilt, speed, pendulum=False, diameter=None, sidearm=None):
        """離したボールが落ちる位置. 振る関節に合わせて離す位置と速度を求める."""
        if sidearm is not None:
            pos, vel = sidearm_release(*sidearm, direction, speed)
            return predict_landing(pos, vel, diameter / 2, self.court['court']['surface_z'])
        eps = 1e-4
        pos = self.ball_center(direction, tilt)
        vel = (self.ball_center(direction, tilt + (eps if pendulum else -eps)) - pos) / eps * speed
        surface = self.court['court']['surface_z']   # 床 (court.yaml)。下投げも同じ床に落ちる
        return predict_landing(pos, vel, (diameter or self.court['ball']['diameter']) / 2, surface)

    def now_s(self):
        return self.get_clock().now().nanoseconds * 1e-9

    def move_to_throw_pose(self, direction, tilt, description):
        _, q = self.arm_joints(direction, tilt)
        state = RobotState(self.moveit.get_robot_model())
        state.set_joint_group_positions(self.p['arm_group'], q)
        state.update()
        self.arm.set_start_state_to_current_state()
        self.arm.set_goal_state(robot_state=state)
        self.run_free(description)

    def send_swing(self, direction, plan, sidearm_tilt=None):
        """振りをコントローラに直接送る. 振り始める時刻 [s] (このノードの時計) を返す."""
        names, _ = self.arm_joints(direction, 0.0)
        traj = JointTrajectory()
        traj.joint_names = list(names)
        for t, angle, vel in plan.points:
            v = np.zeros(len(names))
            if sidearm_tilt is None:
                _, q = self.arm_joints(direction, angle)
                v[names.index(TILT_JOINT)] = vel
                v[names.index(ELBOW_JOINT)] = -self.style.elbow_ratio * vel
            else:
                _, q = self.arm_joints(angle, sidearm_tilt)
                v[names.index(PAN_JOINT)] = vel
            sec = int(t)
            traj.points.append(JointTrajectoryPoint(
                positions=q.tolist(), velocities=v.tolist(),
                time_from_start=Duration(sec=sec, nanosec=int((t - sec) * 1e9))))
        return self.send_throw_trajectory(traj)

    def send_throw_trajectory(self, traj):
        if not self.arm_client.wait_for_server(timeout_sec=5.0):
            raise MotionError('アームのコントローラに接続できません')
        stamp = Time(nanoseconds=int((self.now_s() + self.p['swing_start_delay']) * 1e9))
        traj.header.stamp = stamp.to_msg()
        future = self.arm_client.send_goal_async(FollowJointTrajectory.Goal(trajectory=traj))
        return stamp.nanoseconds * 1e-9, future

    def prepare_roll(self, origin, axis, points):
        """構えの姿勢と、送り出しの軌道を動く前に確かめる."""
        group = self.p['arm_group']
        names = self.moveit.get_robot_model().get_joint_model_group(group).active_joint_model_names
        traj = JointTrajectory(joint_names=list(names))
        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            state = copy.copy(scene.current_state)
            q = np.asarray(state.get_joint_group_positions(group))
            for t, distance, speed in points:
                previous = q
                q = self.solve_ik_near(state, q, origin + axis * distance, pos_tolerance=1e-6)
                if q is None:
                    raise MotionError(f'送り出しの関節角が見つかりません ({distance:.3f} m)')
                if scene.is_state_colliding(robot_state=state, joint_model_group_name=group,
                                            verbose=False):
                    raise MotionError(f'送り出しの途中で他のボールなどに当たります ({distance:.3f} m)')
                jac = state.get_jacobian(group, np.zeros(3))
                v = np.linalg.lstsq(jac, np.r_[axis * speed, np.zeros(3)], rcond=None)[0]
                stamp = round(t * 1e9)
                peak = np.abs(v)
                if t == 0.0:
                    start_state = copy.copy(state)
                else:
                    dt = (stamp - last_stamp) * 1e-9
                    if dt <= 0.0:
                        raise MotionError('送り出しの軌道の時刻が近すぎます')
                    # コントローラの 3 次補間で、点と点の間の関節速度も確かめる
                    average = (q - previous) / dt
                    a = 3 * (last_v + v - 2 * average)
                    b = 2 * (3 * average - 2 * last_v - v)
                    u = np.divide(-b, 2 * a, out=np.zeros_like(a), where=a != 0).clip(0, 1)
                    peak = np.maximum(peak, np.abs(last_v + u * (b + u * a)))
                if np.any(peak > self.joint_speed):
                    raise MotionError('送り出しで関節の速さが限界を超えます (速さを下げてください)')
                last_stamp, last_v = stamp, v
                sec, nanosec = divmod(stamp, 10**9)
                traj.points.append(JointTrajectoryPoint(
                    positions=q.tolist(), velocities=v.tolist(),
                    time_from_start=Duration(sec=sec, nanosec=nanosec)))
        self.arm.set_start_state_to_current_state()
        self.arm.set_goal_state(robot_state=start_state)
        self.run(self.arm, self.short_params, '転がす高さへの下降', group)
        return traj

    def lift_after_roll(self, height):
        """送り出しが途中で止まっても、今の手の位置から上に逃げる."""
        with self.moveit.get_planning_scene_monitor().read_only() as scene:
            position = scene.current_state.get_global_link_transform(self.p['ee_link'])[:3, 3].copy()
        if position[2] < height:
            self.move_hand(position[0], position[1], height, True, '転がしたあとの持ち上げ')

    def cancel_controller_goal(self, sent):
        try:
            handle = sent.result()
            if handle.accepted:
                handle.cancel_goal_async()
        except Exception as e:
            self.get_logger().error(f'コントローラの指令を止められませんでした: {e}')

    def open_gripper_now(self):
        goal = ParallelGripperCommand.Goal()
        goal.command.name = [FINGER_JOINT]
        goal.command.position = [self.p['gripper_open']]
        goal.command.effort = [10.0]
        deadline = time.monotonic() + self.p['gripper_result_timeout']
        sent = self.gripper_client.send_goal_async(goal)
        if not wait_until_done(sent, deadline):
            sent.add_done_callback(self.cancel_controller_goal)
            raise MotionError('指を開く指令の受付が時間切れになりました')
        handle = sent.result()
        if not handle.accepted:
            raise MotionError('指を開く指令をコントローラが受け付けませんでした')
        done = handle.get_result_async()
        if not wait_until_done(done, deadline):
            self.cancel_controller_goal(sent)
            raise MotionError('指を開く指令の結果が時間切れになりました')
        return done.result()

    def measured_release_tilt(self, after, joint=TILT_JOINT):
        """指を開く指令のあと、指が開き始めたときの振る関節の角度を探す."""
        threshold = self.p['gripper_holding'] + 0.05
        with self.joint_log_lock:
            log = list(self.joint_log)
        for stamp, joints in log:
            if stamp >= after and joints.get(FINGER_JOINT, 0.0) > threshold:
                return joints.get(joint, float('nan'))
        return float('nan')

    def choose_aim(self, goal, result):
        """目標から投げ方を決めて result に書く. 決められなければ理由を返す."""
        config = os.path.join(get_package_share_directory('boccia_manipulation'), 'config')
        path = os.path.join(config, self.p['throw_table'] or 'throw_table.yaml')   # 相対パスなら config から
        try:
            entries = targeting.load_table(path)
        except FileNotFoundError:
            return f'狙うための表 {path} がありません (実機なら real_throw_sweep で測って作る)'
        style_ids = {'overhand': ThrowBall.Goal.STYLE_OVERHAND,
                     'underhand': ThrowBall.Goal.STYLE_UNDERHAND,
                     'roll': ThrowBall.Goal.STYLE_ROLL,
                     'pendulum': ThrowBall.Goal.STYLE_PENDULUM,
                     'sidearm': ThrowBall.Goal.STYLE_SIDEARM}
        styles = tuple(name for name, value in style_ids.items() if value == goal.style) or targeting.STYLES
        if not [e for e in entries if e.style in styles]:
            return f'狙うための表 {path} に{"・".join(styles)}の記録がありません (README の「狙って投げる」)'
        radius = targeting.SIDEARM_RADIUS
        sidearm_joints = None
        if 'sidearm' in styles and any(e.style == 'sidearm' for e in entries):
            try:
                style, tilt, radius, _ = self.sidearm_pose()
                sidearm_joints, _ = self.arm_joints(0.0, tilt, style)
            except MotionError as e:
                if styles == ('sidearm',):
                    return str(e)
                styles = tuple(name for name in styles if name != 'sidearm')
        chosen = targeting.aim(entries, goal.target.x, goal.target.y, styles, sidearm_radius=radius)
        if chosen is not None and chosen.style == 'sidearm':
            try:
                self.sidearm_plan(chosen.speed, chosen.direction, sidearm_joints)
            except MotionError as e:
                if styles == ('sidearm',):
                    return str(e)
                styles = tuple(name for name in styles if name != 'sidearm')
                chosen = targeting.aim(entries, goal.target.x, goal.target.y, styles)
        if chosen is None:
            reach = targeting.reach_range(entries, styles, sidearm_radius=radius)
            if reach is None:
                return '表の投げ方で目標に届きません'
            lo, hi = reach
            distance = np.hypot(goal.target.x, goal.target.y)
            return (f'目標 ({goal.target.x:.3f}, {goal.target.y:.3f}) は根元から {distance:.3f} m で、'
                    f'表の届く範囲 {lo:.3f}〜{hi:.3f} m の外です')
        result.style = style_ids[chosen.style]
        result.direction, result.swing_speed = chosen.direction, chosen.speed
        result.release_tilt = (sidearm_release_pan(chosen.direction)
                               if chosen.style == 'sidearm' else chosen.release_tilt)
        result.expected_spread = chosen.spread
        return None

    def execute_throw(self, goal_handle):
        try:
            return self.throw_ball(goal_handle)
        finally:
            self.release_motion()

    def throw_ball(self, goal_handle):
        goal = goal_handle.request
        ball = goal.ball.position
        result = ThrowBall.Result()
        if goal.aim:
            error = self.choose_aim(goal, result)
            if error:
                self.get_logger().error(error)
                result.message = error
                goal_handle.abort()
                return result
        elif goal.style == ThrowBall.Goal.STYLE_AUTO:
            result.message = 'STYLE_AUTO は aim: true のときだけ使えます'
            goal_handle.abort()
            return result
        else:
            result.style, result.direction = goal.style, goal.direction
            result.swing_speed, result.release_tilt = goal.swing_speed, goal.release_tilt
        # ここから下は result に入れた投げ方を使う
        roll = result.style == ThrowBall.Goal.STYLE_ROLL
        if roll:
            result.release_tilt = 0.0
        direction, speed, release_tilt = result.direction, result.swing_speed, result.release_tilt
        underhand = result.style == ThrowBall.Goal.STYLE_UNDERHAND
        pendulum = result.style == ThrowBall.Goal.STYLE_PENDULUM
        sidearm = result.style == ThrowBall.Goal.STYLE_SIDEARM
        sidearm_tilt = None
        if sidearm and math.isfinite(direction):
            result.release_tilt = release_tilt = sidearm_release_pan(direction)
        style_label = 'サイドスロー' if sidearm else '振り子投げ' if pendulum else '下投げ' if underhand else '上投げ'
        aimed = f'目標 ({goal.target.x:.3f}, {goal.target.y:.3f}) を狙う, ' if goal.aim else ''
        motion = (f'速さ {speed:.2f} m/s [転がし]' if roll else
                  f'速さ {speed:.2f} rad/s 離す角度 {release_tilt:+.3f} rad '
                  f'[{style_label}]')
        self.get_logger().info(
            f'投球: {aimed}ボール({ball.x:.3f}, {ball.y:.3f}) 向き {np.degrees(direction):.1f}° {motion}')
        stage = self.stage_reporter(goal_handle, ThrowBall.Feedback)
        p = self.p
        obstacles = list(goal.obstacles)
        names, diameter = self.add_obstacles(goal.ball, obstacles)
        roll_retreat_z = None
        motion_started = False
        swing_started = False
        try:
            stage('check')
            if roll:
                points, release_time, release_distance = plan_roll(
                    speed, p['roll_accel'], p['roll_release_after'])
                surface = self.court['court']['surface_z']
                clearance = p['roll_clearance']
                hand_height = surface + diameter / 2 + clearance + p['grasp_height']
                if not math.isfinite(clearance) or clearance < 0.0:
                    raise MotionError('床との隙間は 0 以上にしてください')
                if hand_height - FINGER_TIP_DEPTH < surface + clearance:
                    raise MotionError('転がす高さでは指先が床に近すぎます')
                reach = p['roll_start_reach']
                if not math.isfinite(direction) or not math.isfinite(reach) or reach <= 0.0:
                    raise MotionError('転がす向きと構える位置を確かめてください')
                axis = np.array([math.cos(direction), math.sin(direction), 0.0])
                origin = axis * reach
                origin[2] = hand_height
                # court.yaml にまだ値がないときは、仕様の仮の値を使う
                resistance = self.court['ball'].get('rolling_resistance', 0.02)
                if not math.isfinite(resistance) or resistance <= 0.0:
                    raise MotionError('ボールの転がり抵抗は正の値にしてください')
                predicted = origin[:2] + axis[:2] * (release_distance + speed**2 / (2 * resistance * GRAVITY))
            elif sidearm:
                self.style, sidearm_tilt, radius, height = self.sidearm_pose()
                joint_names, _ = self.arm_joints(0.0, sidearm_tilt)
                plan = self.sidearm_plan(speed, direction, joint_names)
                self.set_ball(MOVING_BALL, None, 0.0, add=False)
                with self.swing_collision_checker(diameter / 2, obstacles) as collides:
                    steps = math.ceil((plan.end_tilt - plan.start_tilt) / 0.002)
                    for pan in np.linspace(plan.start_tilt, plan.end_tilt, steps + 1):
                        if collides(self.arm_joints(pan, sidearm_tilt)[1]):
                            raise MotionError(f'サイドスローの途中で机などに当たります (根元 {pan:+.3f} rad)')
                predicted = self.predict_throw(direction, release_tilt, speed, diameter=diameter,
                                               sidearm=(radius, height))
                release_time = plan.release_time
            elif pendulum:
                self.style = self.throw_style(result.style)
                plan = plan_pendulum(speed, release_tilt, p['pendulum_ready_tilt'],
                                     p['pendulum_takeback'], p['pendulum_accel'])
                self.set_ball(MOVING_BALL, None, 0.0, add=False)
                self.check_pendulum(direction, plan, diameter / 2)
                predicted = self.predict_throw(direction, release_tilt, speed, pendulum=True, diameter=diameter)
                release_time = plan.release_time
            else:
                self.style = self.throw_style(result.style)
                # 下投げは「減速し始め = 離れる瞬間」なので、離す角度から先の一定速の区間を作らない
                plan = plan_swing(speed, release_tilt, p['swing_accel'],
                                  margin_after=0.0 if underhand else 0.15)
                for tilt in (plan.start_tilt, plan.end_tilt):
                    joint_names, q = self.arm_joints(direction, tilt)
                    # 本当の可動範囲で確かめる (内側に狭めた範囲だと、上投げの肘 0 (上限ちょうど) が範囲外になる)
                    outside = [n for n, a, lo, hi in zip(joint_names, q, self.joint_min, self.joint_max)
                               if not lo - 1e-6 <= a <= hi + 1e-6]
                    if outside:
                        raise MotionError(f'振りの{"始め" if tilt == plan.start_tilt else "終わり"}で '
                                          f'{", ".join(outside)} が可動範囲を超えます '
                                          '(速さを下げるか、離す角度を変えてください)')
                predicted = self.predict_throw(direction, release_tilt, speed)
                release_time = plan.release_time
            self.set_ball(MOVING_BALL, None, 0.0, add=False)
            fingers = (p['gripper_open'], p['gripper_holding'])
            # 投げるときは、なるべく既定の向き (狙いの表を測ったときと同じ向き) でつかむ.
            # 75 mm のボールは握りが浅く、つかむ向きが変わると手の中でのボールの位置が変わって、
            # 同じ振り方でも 8 cm ほど手前に落ちた. 指が他のボールに当たるときだけ向きを変える
            pick_yaw = self.find_free_yaw(
                [((ball.x, ball.y), ball.z + p['grasp_height'], f) for f in fingers],
                DEFAULT_YAW_DEG, 'つかむ場所')
            if pick_yaw != DEFAULT_YAW_DEG:
                self.get_logger().warning(
                    f'隣のボールに指が当たるので、いつもと違う向き ({pick_yaw:.0f}°) でつかみます. '
                    '狙いがずれるかもしれません (置き場のボールは指が開く向き (y) と直角の x 方向に並べる)')
            self.set_ball(MOVING_BALL, ball, diameter)

            motion_started = True
            self.pick_up(stage, ball, diameter, pick_yaw)

            stage('windup')
            if roll:
                above = origin + np.array([0.0, 0.0, p['lift_height']])
                self.move_hand(*above, False, '転がし始める位置の上への移動')
                roll_retreat_z = above[2]
                traj = self.prepare_roll(origin, axis, points)
            elif sidearm:
                self.move_to_throw_pose(plan.start_tilt, sidearm_tilt, 'サイドスローの構えへの移動')
            else:
                if pendulum:
                    self.move_to_throw_pose(direction, p['pendulum_ready_tilt'], '振り子投げの構えへの移動')
                self.move_to_throw_pose(direction, plan.start_tilt, '振り始めの姿勢への移動')

            stage('swing')
            swing_started = True
            if roll:
                start, sent = self.send_throw_trajectory(traj)
            else:
                start, sent = self.send_swing(direction, plan, sidearm_tilt)
            deadline = time.monotonic() + p['swing_result_timeout']
            release_at = (start + release_time - goal.release_lead
                          - (p['underhand_open_lead'] if underhand else 0.0))
            while (not sent.done() and self.now_s() < release_at
                   and time.monotonic() < deadline and not goal_handle.is_cancel_requested):
                time.sleep(0.0005)
            if goal_handle.is_cancel_requested:
                sent.add_done_callback(self.cancel_controller_goal)
                raise MotionError('キャンセルされました')
            if not sent.done() or self.now_s() >= release_at:
                sent.add_done_callback(self.cancel_controller_goal)
                raise MotionError('指を開く時刻までに振りの軌道が受け付けられませんでした')
            handle = sent.result()
            if not handle.accepted:
                raise MotionError('振りの軌道をコントローラが受け付けませんでした')
            done = handle.get_result_async()
            try:
                while self.now_s() < release_at:
                    check_swing_result(done)
                    if goal_handle.is_cancel_requested:
                        raise MotionError('キャンセルされました')
                    if time.monotonic() >= deadline:
                        raise MotionError('指を開く時刻までの待ち時間が切れました')
                    time.sleep(0.0005)
                if goal_handle.is_cancel_requested:
                    raise MotionError('キャンセルされました')
                check_swing_result(done)
                if time.monotonic() >= deadline:
                    raise MotionError('指を開く時刻までの待ち時間が切れました')
                commanded = self.now_s()
                opened = self.open_gripper_now()
                time.sleep(0.3)   # joint_states が届くのを少し待つ
                angle = self.measured_release_tilt(commanded, PAN_JOINT if sidearm else TILT_JOINT)
                if not roll:
                    result.actual_release_tilt = angle
                check_gripper_open(opened, angle)
                result.released = True
                self.attach_ball(MOVING_BALL, None, 0.0, attach=False)
            finally:
                # 指を開かなかったときも、期限までは振りを止めずに最後まで待つ
                # (速く振っている途中で止めると、実機では関節に大きな負荷がかかる)
                if not wait_until_done(done, deadline):
                    self.cancel_controller_goal(sent)
                    raise MotionError('振りの結果が時間切れになりました')
            check_swing_result(done)
            swing_started = False
            result.predicted_landing.x, result.predicted_landing.y = predicted
            surface = self.court['court']['surface_z']   # 床 (court.yaml)。下投げも同じ床に落ちる
            result.predicted_landing.z = surface + diameter / 2

            if roll:
                # コントローラが完了を返したあとも関節が動くと、次の軌道の開始位置がずれる
                time.sleep(p['roll_settle_time'])
                stage('lift')
                self.lift_after_roll(roll_retreat_z)
                roll_retreat_z = None

            stage('home')
            self.move_home()
        except Exception as e:
            # 振りや指の動きに失敗したときは、後片付けで指を開いたりアームを動かしたりしない
            recover = not swing_started and (not (pendulum or sidearm) or motion_started)
            return self.finish_with_error(goal_handle, result, e, names, roll_retreat_z,
                                          recover=recover)

        self.clear_balls(names)
        result.success = True
        if roll:
            result.message = f'転がしました (止まる位置の予想 {predicted[0]:.3f}, {predicted[1]:.3f})'
        else:
            result.message = (f'投げました (予想の落下位置 {predicted[0]:.3f}, {predicted[1]:.3f}、'
                              f'指が開き始めた角度 {result.actual_release_tilt:+.3f} rad)')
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
