"""look.py のテスト (ROS を起動せずに動く)."""

import pytest
from boccia_manipulation.look import Seen, merge_sightings


def test_same_ball_from_two_poses_becomes_one():
    sightings = [Seen(2, 0.30, 0.00, 0.04, 0) for _ in range(5)]
    sightings += [Seen(2, 0.31, 0.00, 0.04, 1) for _ in range(5)]
    balls = merge_sightings(sightings, {0: 5, 1: 5}, 0.04, 0.5)
    assert len(balls) == 1
    assert balls[0].x == pytest.approx(0.305)


def test_different_kinds_stay_separate():
    sightings = [Seen(1, 0.30, 0.0, 0.04), Seen(2, 0.30, 0.0, 0.04)]
    assert len(merge_sightings(sightings, {0: 1}, 0.04, 0.5)) == 2


def test_rare_detection_is_dropped():
    sightings = [Seen(2, 0.30, 0.0, 0.04) for _ in range(9)] + [Seen(2, 0.50, 0.2, 0.04)]
    balls = merge_sightings(sightings, {0: 10}, 0.04, 0.5)
    assert [round(b.x, 2) for b in balls] == [0.30]


def test_ball_seen_in_only_one_of_two_poses_is_kept():
    balls = merge_sightings([Seen(2, 0.30, 0.0, 0.04, 1) for _ in range(5)], {0: 5, 1: 5}, 0.04, 0.5)
    assert len(balls) == 1
