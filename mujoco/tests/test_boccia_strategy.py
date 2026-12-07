"""作戦の環境で、投げ方と試合のルールを確かめる."""

import inspect
import sys
from pathlib import Path

import mujoco
import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'mujoco'))
from envs.boccia_strategy import (  # noqa: E402
    BALLS_PER_SIDE, BLUE, JACK, OBS_SIZE, RED, SETTLE_SPEED, BocciaStrategyEnv, ThrowModel, next_thrower,
)


def play(env, seed):
    obs, _ = env.reset(seed=seed)
    assert obs.shape == (OBS_SIZE,)
    assert env.observation_space.contains(obs)
    observations = [obs]
    rewards = []
    for _ in range(BALLS_PER_SIDE):
        obs, reward, done, truncated, info = env.step(np.array([0.0, 0.0], np.float32))
        assert env.observation_space.contains(obs)
        assert not truncated
        observations.append(obs)
        rewards.append(reward)
        if done:
            assert reward == info['score']
            assert rewards[:-1] == [0.0] * (len(rewards) - 1)
            return observations, rewards, info
    pytest.fail('ロボットが 3 球投げても試合が終わりませんでした')


@pytest.mark.parametrize('robot_first', [True, False])
def test_observation_and_end(robot_first):
    env = BocciaStrategyEnv(robot_first=robot_first)
    observations, _, _ = play(env, seed=12)
    assert all(obs[-1] == float(robot_first) for obs in observations)


def test_same_seed():
    env = BocciaStrategyEnv(opponent='mixed')
    first = play(env, seed=43)
    play(env, seed=17)
    again = play(env, seed=43)
    np.testing.assert_array_equal(first[0], again[0])
    assert first[1:] == again[1:]


@pytest.mark.parametrize('v', [0.3, 0.9, 1.5])
def test_rolling_stop_distance(v):
    env = BocciaStrategyEnv()
    radius = env.court['radius']
    env.set_ball(1, (0.0, 0.0, radius), (v, 0.0, 0.0))
    env.data.qvel[10] = v / radius  # すべらずに転がるように、初めから回しておく
    deceleration = env.court['rolling_resistance'] * abs(env.model.opt.gravity[2])
    stop_time = v / deceleration
    # MuJoCo では止まる直前にゆっくり減速するので、静止するまで余分に待つ.
    steps = int((stop_time + 5.0) / env.model.opt.timestep)
    mujoco.mj_step(env.model, env.data, nstep=steps)

    assert np.max(np.abs(env.data.qvel[6:12])) < SETTLE_SPEED
    assert env.ball_pos(1)[0] == pytest.approx(v**2 / (2 * deceleration), rel=0.15)


def test_landing_does_not_overlap(monkeypatch):
    env = BocciaStrategyEnv(robot_first=True)
    env.reset(seed=42)
    env.set_ball(JACK, (0.40, 0.0, env.court['jack_radius']))
    env.set_ball(4, (0.325, 0.0, env.court['radius']))
    env.thrown[BLUE].append(4)
    monkeypatch.setattr(env, 'settle', lambda: None)

    env.throw(RED, env.ball_pos(JACK)[:2], ThrowModel(roll=0.06, sigma=0.0, short_prob=0.0))
    pos = env.ball_pos(1)[:2]
    assert pos[0] == pytest.approx(0.25)
    for other in (JACK, 4):
        assert np.linalg.norm(env.ball_pos(other)[:2] - pos) >= 2 * env.court['radius']
    assert env.data.qvel[6] == pytest.approx(env.speed_for_roll(0.15))


def test_landing_blocked_at_front_edge(monkeypatch):
    env = BocciaStrategyEnv(robot_first=True)
    env.reset(seed=42)
    edge = env.court['rect'][0]
    env.set_ball(JACK, (edge + 0.07, 0.0, env.court['jack_radius']))
    monkeypatch.setattr(env, 'settle', lambda: None)

    env.throw(RED, env.ball_pos(JACK)[:2], ThrowModel(roll=0.06, sigma=0.0, short_prob=0.0))
    assert env.left(RED) == BALLS_PER_SIDE - 1
    assert env.team_positions(RED) == []


def test_jack_out_ends_match(monkeypatch):
    env = BocciaStrategyEnv(robot_first=True, shaping=True)
    env.reset(seed=9)
    x_max = env.court['rect'][1]
    monkeypatch.setattr(env, 'settle', lambda: env.set_ball(JACK, (x_max + 0.01, 0.0, 0.04)))
    _, reward, done, truncated, info = env.step(np.zeros(2, np.float32))
    assert done and not truncated
    assert reward == 0
    assert info == {'score': 0, 'win': False, 'lose': False}
    assert not env.thrown[BLUE]


def test_tie_tolerance():
    assert next_thrower(0.08, 0.09, 2, 2, 'robot') == 'robot'
    assert next_thrower(0.08, 0.10, 2, 2, 'robot') == 'human'
    assert next_thrower(0.08, 0.09, 2, 2, 'robot', tie_tolerance=0.0) == 'human'


def test_next_thrower_matches_ros(monkeypatch):
    interfaces = pytest.importorskip('boccia_interfaces.msg', exc_type=ImportError)
    monkeypatch.syspath_prepend(str(ROOT / 'ros2_ws/src/boccia/boccia_game'))
    from boccia_game.match import next_thrower as ros_next

    has_tolerance = 'tie_tolerance' in inspect.signature(ros_next).parameters

    def ball(kind, xy):
        msg = interfaces.Ball()
        msg.type = kind
        msg.position.x, msg.position.y = map(float, xy)
        return msg

    env = BocciaStrategyEnv(robot_first=True, tie_tolerance=0.0)
    env.reset(seed=34)
    radius = env.court['radius']
    env.set_ball(JACK, (0.40, 0.0, env.court['jack_radius']))
    kinds = {JACK: interfaces.Ball.TYPE_JACK, RED: interfaces.Ball.TYPE_RED,
             BLUE: interfaces.Ball.TYPE_BLUE}
    for first in ('robot', 'human'):
        env.first = first
        for red, blue in [(None, None), (0.60, None), (0.60, 0.32), (0.33, 0.32),
                          (0.34, 0.32), (0.32, 0.32)]:
            env.thrown = {RED: [], BLUE: []}
            balls = [ball(kinds[JACK], env.ball_pos(JACK)[:2])]
            for team, i, x in [(RED, 1, red), (BLUE, 4, blue)]:
                if x is not None:
                    env.set_ball(i, (x, 0.0, radius))
                    env.thrown[team].append(i)
                    balls.append(ball(kinds[team], env.ball_pos(i)[:2]))
            for last in (None, 'robot', 'human'):
                env.last = last
                args = (balls, kinds[RED], kinds[BLUE], env.court['rect'],
                        env.left(RED), env.left(BLUE), first, last)
                assert env.who_next() == ros_next(*args)
                if has_tolerance:
                    env.tie_tolerance = 0.015
                    assert env.who_next() == ros_next(*args, tie_tolerance=0.015)
                    env.tie_tolerance = 0.0


def test_exported_policy_matches_training(monkeypatch):
    import pickle

    from stable_baselines3 import PPO

    game_dir = ROOT / 'ros2_ws/src/boccia/boccia_game'
    monkeypatch.syspath_prepend(str(game_dir))
    strategy = pytest.importorskip('boccia_game.strategy_policy', exc_type=ImportError)
    run = ROOT / 'mujoco/runs/strategy_20261130_134101'
    if not (run / 'model.zip').is_file() or not (run / 'vecnormalize.pkl').is_file():
        pytest.skip('比較に使う学習結果がありません')

    model = PPO.load(run / 'model.zip', device='cpu')
    with (run / 'vecnormalize.pkl').open('rb') as f:
        normalizer = pickle.load(f)
    policy = strategy.load_policy(game_dir / 'policies/strategy_v1.npz')

    env = BocciaStrategyEnv()
    env.first = 'human'
    jack = (0.40, 0.02)
    robot = [(0.30, 0.04), (0.43, 0.02)]
    human = [(0.60, 0.01), (0.41, -0.05)]
    env.set_ball(JACK, (*jack, env.court['jack_radius']))
    env.thrown = {RED: [1, 2], BLUE: [4, 5]}
    for i, xy in zip((1, 2, 4, 5), robot + human):
        env.set_ball(i, (*xy, env.court['radius']))

    obs = strategy.build_observation(jack, robot, human, env.left(RED), env.left(BLUE), False)
    np.testing.assert_array_equal(obs, env.observation())
    expected, _ = model.predict(normalizer.normalize_obs(env.observation()), deterministic=True)
    action = strategy.act(policy, obs)
    np.testing.assert_allclose(action, expected, atol=1e-5, rtol=0)
    np.testing.assert_allclose(strategy.action_to_target(action, jack), env.action_to_target(action))
