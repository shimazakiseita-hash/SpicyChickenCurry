"""作戦の環境で、投げ方と試合のルールを確かめる."""

from dataclasses import replace
import inspect
import sys
from pathlib import Path

import mujoco
import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'mujoco'))
from envs.boccia_strategy import (  # noqa: E402
    BALLS_PER_SIDE, BLUE, JACK, OBS_SIZE, RED, ROBOT_THROWS, SETTLE_SPEED,
    BocciaStrategyEnv, ThrowModel, next_thrower,
)


def play(env, seed):
    obs, _ = env.reset(seed=seed)
    assert obs.shape == (OBS_SIZE,) == (41,)
    assert env.observation_space.contains(obs)
    observations = [obs]
    rewards = []
    for _ in range(BALLS_PER_SIDE):
        obs, reward, done, truncated, info = env.step(np.zeros(3, np.float32))
        assert env.observation_space.contains(obs)
        assert not truncated
        observations.append(obs)
        rewards.append(reward)
        if done:
            assert reward == info['score']
            assert rewards[:-1] == [0.0] * (len(rewards) - 1)
            return observations, rewards, info
    pytest.fail(f'ロボットが {BALLS_PER_SIDE} 球投げても試合が終わりませんでした')


@pytest.mark.parametrize('robot_first', [True, False])
def test_observation_and_end(robot_first):
    env = BocciaStrategyEnv(robot_first=robot_first)
    observations, _, _ = play(env, seed=12)
    assert len(observations) == BALLS_PER_SIDE + 1
    assert env.left(RED) == env.left(BLUE) == 0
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
    floor = env.court['surface_z']
    env.set_ball(1, (0.0, 0.0, floor + radius), (v, 0.0, 0.0))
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
    env.set_ball(JACK, (1.00, 0.0, env.court['jack_radius'] + env.court['surface_z']))
    env.set_ball(4, (0.925, 0.0, env.court['radius'] + env.court['surface_z']))
    env.thrown[BLUE].append(4)
    monkeypatch.setattr(env, 'settle', lambda: None)

    env.throw(RED, env.ball_pos(JACK)[:2], ThrowModel(roll=0.06, sigma=0.0, short_prob=0.0))
    pos = env.ball_pos(1)[:2]
    assert pos[0] == pytest.approx(0.85)
    for other in (JACK, 4):
        assert np.linalg.norm(env.ball_pos(other)[:2] - pos) >= 2 * env.court['radius']
    assert env.data.qvel[6] == pytest.approx(env.speed_for_roll(0.15))


def test_landing_blocked_at_front_edge(monkeypatch):
    env = BocciaStrategyEnv(robot_first=True)
    env.reset(seed=42)
    edge = env.court['rect'][0]
    env.set_ball(JACK, (edge + 0.07, 0.0, env.court['jack_radius'] + env.court['surface_z']))
    monkeypatch.setattr(env, 'settle', lambda: None)

    env.throw(RED, env.ball_pos(JACK)[:2], ThrowModel(roll=0.06, sigma=0.0, short_prob=0.0))
    assert env.left(RED) == BALLS_PER_SIDE - 1
    assert env.team_positions(RED) == []


def test_jack_out_ends_match(monkeypatch):
    env = BocciaStrategyEnv(robot_first=True, shaping=True)
    env.reset(seed=9)
    x_max = env.court['rect'][1]
    monkeypatch.setattr(env, 'settle', lambda: env.set_ball(JACK, (x_max + 0.01, 0.0, env.court['surface_z'] + env.court['jack_radius'])))
    _, reward, done, truncated, info = env.step(np.zeros(3, np.float32))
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
    env.set_ball(JACK, (1.00, 0.0, env.court['jack_radius'] + env.court['surface_z']))
    kinds = {JACK: interfaces.Ball.TYPE_JACK, RED: interfaces.Ball.TYPE_RED,
             BLUE: interfaces.Ball.TYPE_BLUE}
    for first in ('robot', 'human'):
        env.first = first
        for red, blue in [(None, None), (1.60, None), (1.60, 0.92), (0.93, 0.92),
                          (0.94, 0.92), (0.92, 0.92)]:
            env.thrown = {RED: [], BLUE: []}
            balls = [ball(kinds[JACK], env.ball_pos(JACK)[:2])]
            for team, i, x in [(RED, 1, red), (BLUE, 1 + BALLS_PER_SIDE, blue)]:
                if x is not None:
                    env.set_ball(i, (x, 0.0, env.court['surface_z'] + radius))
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


@pytest.mark.parametrize(('selector', 'style'), [
    (-1.0, 'overhand'), (-1 / 3, 'pendulum'), (0.0, 'pendulum'),
    (1 / 3, 'sidearm'), (1.0, 'sidearm'),
])
def test_action_selects_style_and_clips_reach(selector, style):
    env = BocciaStrategyEnv()
    assert env.action_space.shape == (3,)
    x = (env.court['rect'][0] if style == 'sidearm' else env.court['rect'][1])
    env.set_ball(JACK, (x, 0, env.court['surface_z'] + env.court['jack_radius']))
    chosen, target = env.action_to_target([selector, 1, 1])
    low, high = ROBOT_THROWS[style].reach
    assert chosen == style
    np.testing.assert_allclose(target, [np.clip(x + 0.15, low, high), 0], atol=1e-12)


def test_sidearm_rolls_in_from_the_right(monkeypatch):
    # ROS と同じ向き: 根元の右横 (y < 0) で離し、左寄り (+y の向き) に転がる
    env = BocciaStrategyEnv(robot_first=True)
    env.reset(seed=42)
    monkeypatch.setattr(env, 'settle', lambda: None)
    model = ROBOT_THROWS['sidearm']
    target = np.array([1.1, 0.0])
    # ばらつきを消して、着地点と転がる向きだけを見る.
    env.throw(RED, target, replace(model, sigma=0, sigma_side=0))
    land = env.ball_pos(1)[:2]
    velocity = env.data.qvel[6:8]
    assert land[1] < 0 and velocity[1] > 0
    np.testing.assert_allclose(land + model.roll * velocity / np.linalg.norm(velocity), target)


def test_floor_and_supply():
    env = BocciaStrategyEnv(robot_first=True)
    assert env.court['rect'] == pytest.approx((0.60, 1.50, -0.50, 0.50))
    np.testing.assert_allclose(env.ball_pos(2)[:2], env.court['supply'])
    assert env.ball_pos(2)[2] == pytest.approx(env.court['surface_z'] + env.court['radius'])
    env.reset(seed=42)
    assert env.ball_pos(JACK)[2] == pytest.approx(env.court['surface_z'] + env.court['jack_radius'])
    assert env.roll_table[1][-1] > max(model.roll for model in ROBOT_THROWS.values())


def test_exported_policy_matches_training(monkeypatch, tmp_path):
    from stable_baselines3 import PPO
    from stable_baselines3.common.vec_env import DummyVecEnv, VecNormalize

    from export_strategy import export_strategy

    game_dir = ROOT / 'ros2_ws/src/boccia/boccia_game'
    monkeypatch.syspath_prepend(str(game_dir))
    from boccia_game import strategy_policy

    env = BocciaStrategyEnv()
    norm = VecNormalize(DummyVecEnv([lambda: env]), norm_reward=False)
    model = PPO('MlpPolicy', norm, device='cpu', seed=42)
    env.first = 'human'
    jack = (1.10, 0.02)
    robot = [(0.90, 0.04), (1.13, 0.02), (0.70, 0.0), (1.05, -0.15), (1.2, 0.2), (1.4, 0.2)]
    human = [(1.60, 0.01), (1.11, -0.05)]
    floor = env.court['surface_z']
    env.set_ball(JACK, (*jack, floor + env.court['jack_radius']))
    robot_ids = list(range(1, 1 + len(robot)))
    human_ids = list(range(1 + BALLS_PER_SIDE, 1 + BALLS_PER_SIDE + len(human)))
    env.thrown = {RED: robot_ids, BLUE: human_ids}
    for i, xy in zip(robot_ids + human_ids, robot + human):
        env.set_ball(i, (*xy, floor + env.court['radius']))

    obs = strategy_policy.build_observation(jack, robot, human, env.left(RED), env.left(BLUE), False)
    np.testing.assert_array_equal(obs, env.observation())
    norm.obs_rms.update(np.stack([obs + 0.2, obs - 0.1]))
    (tmp_path / 'config.json').write_text('{}')
    norm.save(tmp_path / 'vecnormalize.pkl')
    path = tmp_path / 'policy.npz'
    for selector in (-0.8, 0, 0.8):
        model.policy.action_net.bias.data[0] = selector
        model.save(tmp_path / 'model.zip')
        export_strategy(tmp_path, path)
        policy = strategy_policy.load_policy(path)
        expected, _ = model.predict(norm.normalize_obs(env.observation()), deterministic=True)
        expected_style, expected_target = env.action_to_target(expected)
        style, target = strategy_policy.act(policy, obs)
        assert style == expected_style
        np.testing.assert_allclose(target, expected_target, atol=1e-5, rtol=0)
    norm.close()


def test_sidearm_direction_matches_ros(monkeypatch):
    """サイドスローの投げる向きが、ROS (targeting.sidearm_tangent) と同じになる."""
    import math
    targeting = pytest.importorskip('boccia_manipulation.targeting')
    env = BocciaStrategyEnv(robot_first=True)
    env.reset(seed=1)
    monkeypatch.setattr(env, 'settle', lambda: None)
    model = ROBOT_THROWS['sidearm']
    for target in ([1.1, 0.0], [1.0, 0.2], [1.2, -0.25]):
        env.reset(seed=1)
        env.throw(RED, np.array(target), replace(model, sigma=0, sigma_side=0))
        velocity = env.data.qvel[6:8]
        ros_direction, _ = targeting.sidearm_tangent(target[0], target[1], model.release_side)
        assert math.atan2(velocity[1], velocity[0]) == pytest.approx(ros_direction, abs=1e-6)
