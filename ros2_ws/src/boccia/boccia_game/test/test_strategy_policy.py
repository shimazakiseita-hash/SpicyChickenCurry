"""書き出した作戦で、盤面から投げ方と狙いを決められることを確かめる."""

from pathlib import Path

import numpy as np
import pytest

from boccia_game.strategy_policy import act, action_to_target, build_observation, load_policy


@pytest.mark.parametrize(('selector', 'expected'), [
    (-1, 'overhand'), (-1 / 3, 'pendulum'), (1 / 3, 'sidearm'), (1, 'sidearm'),
])
def test_strategy_policy(selector, expected):
    policy = {
        'obs_mean': np.zeros(23), 'obs_var': np.ones(23), 'obs_clip': 10.0, 'obs_eps': 1e-8,
        'hidden_layers': 0, 'activation': np.array('Tanh'), 'max_offset': 0.15,
        'w_out': np.zeros((3, 23)), 'b_out': np.array([selector, 0, -1]),
        'styles': ('overhand', 'pendulum', 'sidearm'), 'style_bounds': (-1 / 3, 1 / 3),
        'reach': [(0.5, 1.53), (0.66, 0.97), (0.91, 1.59)],
    }
    jack = (1.10, 0.0)
    obs = build_observation(jack, [(0.95, 0.02), (0.31, 0.02)], [(1.18, 0.03)], 1, 2, True)
    assert obs.shape == (23,)
    np.testing.assert_allclose(obs[4:10], [-0.15, 0.02, 1, 0, 0, 0])
    style, target = act(policy, obs)
    assert style == expected
    np.testing.assert_allclose(target, [0.97 if style == 'pendulum' else 1.10, 0])


def test_legacy_strategy_policy():
    path = Path(__file__).resolve().parents[1] / 'policies/strategy_v1.npz'
    policy = load_policy(path)
    jack = (0.40, 0.0)
    obs = build_observation(jack, [(0.31, 0.02)], [(0.48, 0.03)], 2, 2, True,
                            court_rect=(0.15, 0.55, -0.25, 0.25))
    result = act(policy, obs)
    assert result[0] == 'overhand'
    target = action_to_target(result, jack)
    assert 0.22 - 1e-12 <= np.linalg.norm(target) <= 0.54 + 1e-12
