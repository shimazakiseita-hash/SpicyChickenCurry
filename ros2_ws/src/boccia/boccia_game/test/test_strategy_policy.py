"""書き出した作戦で、盤面から狙いを決められることを確かめる."""

from pathlib import Path

import numpy as np

from boccia_game.strategy_policy import act, action_to_target, build_observation, load_policy


def test_strategy_policy():
    path = Path(__file__).resolve().parents[1] / 'policies/strategy_v1.npz'
    policy = load_policy(path)
    jack = (0.40, 0.0)
    obs = build_observation(jack, [(0.31, 0.02)], [(0.48, 0.03)], 2, 2, True)

    assert obs.shape == (23,)
    action = act(policy, obs)
    assert action.shape == (2,)
    assert np.all((-1 <= action) & (action <= 1))
    target = action_to_target(action, jack)
    assert 0.22 - 1e-12 <= np.linalg.norm(target) <= 0.54 + 1e-12
