"""書き出した作戦で、盤面から投げ方と狙いを決められることを確かめる."""

import numpy as np
import pytest

from boccia_game.strategy_policy import act, build_observation, load_policy


@pytest.mark.parametrize(('selector', 'expected'), [
    (-1, 'overhand'), (-1 / 3, 'pendulum'), (1 / 3, 'sidearm'), (1, 'sidearm'),
])
def test_strategy_policy(selector, expected):
    policy = {
        'obs_mean': np.zeros(41), 'obs_var': np.ones(41), 'obs_clip': 10.0, 'obs_eps': 1e-8,
        'hidden_layers': 0, 'activation': np.array('Tanh'), 'max_offset': 0.15,
        'w_out': np.zeros((3, 41)), 'b_out': np.array([selector, 0, -1]),
        'styles': ('overhand', 'pendulum', 'sidearm'), 'style_bounds': (-1 / 3, 1 / 3),
        'reach': [(0.5, 1.53), (0.66, 0.97), (0.91, 1.59)],
    }
    jack = (1.10, 0.0)
    obs = build_observation(jack, [(0.95, 0.02), (0.31, 0.02)], [(1.18, 0.03)], 1, 2, True)
    assert obs.shape == (41,)
    np.testing.assert_allclose(obs[4:10], [-0.15, 0.02, 1, 0, 0, 0])
    np.testing.assert_allclose(obs[:4], [*jack, 1 / 6, 2 / 6])
    np.testing.assert_allclose(obs[22:25], [0.08, 0.03, 1])
    assert obs[-1] == 1
    style, target = act(policy, obs)
    assert style == expected
    np.testing.assert_allclose(target, [0.97 if style == 'pendulum' else 1.10, 0])


def test_legacy_strategy_policy(tmp_path):
    path = tmp_path / 'strategy_v1.npz'
    np.savez(path, obs_mean=np.zeros(23), obs_var=np.ones(23))
    with pytest.raises(ValueError, match='23 次元.*必要 41 次元'):
        load_policy(path)
