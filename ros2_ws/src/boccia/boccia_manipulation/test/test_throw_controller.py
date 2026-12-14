"""投球中のコントローラの返事と、指が開いたかの判定を確かめる."""

import math
from concurrent.futures import Future
from types import SimpleNamespace

import pytest
from action_msgs.msg import GoalStatus
from control_msgs.action import FollowJointTrajectory, ParallelGripperCommand

from boccia_manipulation.move_ball_server import (
    MotionError, MoveBallServer, check_gripper_open, check_swing_result,
)


@pytest.mark.parametrize('status, reached_goal, angle, error', [
    (GoalStatus.STATUS_SUCCEEDED, True, 0.25, None),
    (GoalStatus.STATUS_SUCCEEDED, True, math.nan, '指が開いたか確認できません'),
    (GoalStatus.STATUS_SUCCEEDED, False, 0.25, '最後まで終わりませんでした'),
    (GoalStatus.STATUS_ABORTED, True, 0.25, '最後まで終わりませんでした'),
])
def test_check_gripper_open(status, reached_goal, angle, error):
    response = SimpleNamespace(
        status=status, result=ParallelGripperCommand.Result(reached_goal=reached_goal))
    if error is None:
        check_gripper_open(response, angle)
    else:
        with pytest.raises(MotionError, match=error):
            check_gripper_open(response, angle)


@pytest.mark.parametrize('accepted, accepted_in_time, error, cancel_count', [
    (False, True, '受け付けませんでした', 0),
    (True, False, '受付が時間切れ', 1),
    (True, True, '結果が時間切れ', 1),
])
def test_open_gripper_checks_acceptance_and_timeout(accepted, accepted_in_time, error, cancel_count):
    sent = Future()
    cancellations = []
    handle = SimpleNamespace(
        accepted=accepted, get_result_async=Future,
        cancel_goal_async=lambda: cancellations.append(True))
    if accepted_in_time:
        sent.set_result(handle)
    server = SimpleNamespace(
        p={'gripper_open': 0.7, 'gripper_result_timeout': 0.0},
        gripper_client=SimpleNamespace(send_goal_async=lambda _: sent),
        cancel_controller_goal=lambda future: MoveBallServer.cancel_controller_goal(server, future),
    )

    with pytest.raises(MotionError, match=error):
        MoveBallServer.open_gripper_now(server)
    if not accepted_in_time:
        sent.set_result(handle)
    assert len(cancellations) == cancel_count


def test_swing_can_continue_while_waiting_for_result():
    done = Future()
    check_swing_result(done)


@pytest.mark.parametrize('status, code, failed', [
    (GoalStatus.STATUS_SUCCEEDED, FollowJointTrajectory.Result.SUCCESSFUL, False),
    (GoalStatus.STATUS_ABORTED, FollowJointTrajectory.Result.SUCCESSFUL, True),
    (GoalStatus.STATUS_SUCCEEDED, FollowJointTrajectory.Result.PATH_TOLERANCE_VIOLATED, True),
])
def test_swing_result_before_opening(status, code, failed):
    done = Future()
    done.set_result(SimpleNamespace(
        status=status, result=FollowJointTrajectory.Result(error_code=code)))
    if failed:
        with pytest.raises(MotionError, match='振りが最後まで終わりませんでした'):
            check_swing_result(done)
    else:
        check_swing_result(done)
