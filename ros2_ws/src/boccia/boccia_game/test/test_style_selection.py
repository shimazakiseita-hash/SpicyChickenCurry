"""球の並びと距離で投げ方が変わることを確かめる."""

import pytest

from boccia_game.style_selection import choose_style

COURT = (0.60, 1.50, -0.50, 0.50)
REACH = {'sidearm': (0.82, 1.55), 'pendulum': (0.66, 0.96), 'overhand': (0.51, 1.41)}


@pytest.mark.parametrize('target, balls, styles, expected', [
    ((0.90, 0.0), [(0.70, 0.02)], REACH, ('sidearm', '手前の球をよけて横から')),
    ((0.90, 0.0), [(0.70, 0.04)], REACH, ('pendulum', '近いので、ふわっと下投げ')),
    ((0.90, 0.0), [(0.70, 0.02), (0.75, -0.13)], REACH, ('pendulum', '近いので、ふわっと下投げ')),
    ((0.80, 0.0), [(0.70, 0.0)], REACH, ('pendulum', '近いので、ふわっと下投げ')),
    ((0.90, 0.0), [], {'overhand': REACH['overhand']}, ('overhand', '遠いので上投げ')),
    ((0.95, 0.0), [], REACH, ('overhand', '遠いので上投げ')),
    ((1.45, 0.0), [], REACH, (None, '狙いに合う投げ方がありません')),
    ((1.60, 0.0), [], REACH, (None, '狙いに合う投げ方がありません')),
])
def test_choose_style(target, balls, styles, expected):
    assert choose_style(target, (1.10, 0.15), balls, styles, COURT) == expected


def test_near_threshold_can_be_changed():
    style, _ = choose_style((0.95, 0.0), (1.10, 0.15), [], REACH, COURT, near_threshold=0.96)
    assert style == 'pendulum'
