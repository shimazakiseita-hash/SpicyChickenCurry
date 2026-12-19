"""fake_ball_publisher のシナリオ読み込みのテスト (ROS を起動せずに動く).

    colcon test --packages-select boccia_sim && colcon test-result --verbose
"""

from pathlib import Path

import pytest
import yaml
from boccia_interfaces.msg import Ball
from boccia_sim.fake_ball_publisher import PlacedBalls, scenario_to_balls

SCENARIO = Path(__file__).resolve().parents[1] / 'config' / 'scenario_default.yaml'


def test_default_scenario():
    scenario = yaml.safe_load(SCENARIO.read_text())
    balls = scenario_to_balls(scenario, ball_diameter=0.043, jack_diameter=0.04)

    assert [b.type for b in balls] == [Ball.TYPE_JACK] + [Ball.TYPE_RED] * 6   # 2026-12-14: 6 球ずつ
    assert [b.id for b in balls] == [1, 2, 3, 4, 5, 6, 7]
    assert balls[0].diameter == pytest.approx(0.04)
    assert balls[1].diameter == pytest.approx(0.043)
    assert balls[0].position.x == pytest.approx(1.10)   # 2026-12-07: コートを 0.6〜1.5 m に
    assert balls[0].position.z == pytest.approx(-0.6825)   # 2026-12-19: 机 72 cm
    # 置き場はアームの左後ろに 3 個 × 2 列 (2026-12-14)
    assert [b.position.x for b in balls[1:]] == pytest.approx([-0.20, -0.10, 0.00, -0.14, -0.05, 0.04])   # 2026-12-20: 後ろの列を届く位置へ
    assert [b.position.y for b in balls[1:]] == pytest.approx([0.28] * 3 + [0.40] * 3)
    assert all(b.position.z == pytest.approx(0.0375) for b in balls[1:])
    assert all(b.confidence == 1.0 for b in balls)


def test_unknown_type_is_rejected():
    scenario = {'balls': [{'type': 'green', 'x': 0.0, 'y': 0.0, 'z': 0.0}]}
    with pytest.raises(ValueError, match='green'):
        scenario_to_balls(scenario, 0.043, 0.043)


def test_placed_balls_keep_distinct_ids_after_removal_and_reset():
    placed = PlacedBalls(first_id=8)
    placed.add('blue', 1.0, 0.0)
    placed.add('red', 1.0, 0.04)
    assert placed.balls == {8: ('blue', 1.0, 0.0), 9: ('red', 1.0, 0.04)}

    placed.remove(1.0, 0.03)
    placed.add('red', 1.0, 0.04)
    assert list(placed.balls) == [8, 10]

    placed.clear()
    assert not placed.balls
    placed.add('blue', 1.0, 0.0)
    assert list(placed.balls) == [11]


def test_remove_only_within_six_centimeters():
    placed = PlacedBalls(first_id=8)
    placed.remove(1.0, 0.0)
    placed.add('blue', 1.0, 0.0)
    placed.remove(1.0, 0.061)
    assert list(placed.balls) == [8]
    placed.remove(1.0, 0.06)
    assert not placed.balls
