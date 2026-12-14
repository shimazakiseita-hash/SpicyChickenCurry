#!/usr/bin/env python3
"""作戦を比べる: 同じジャックの位置・同じばらつきの乱数で何試合もして、得点と勝率を出す.

使い方 (リポジトリのルートで):
    .venv/bin/python mujoco/eval_strategy.py                                   # ルールで狙う上投げとランダム
    .venv/bin/python mujoco/eval_strategy.py mujoco/runs/strategy_<日時>       # 学習した作戦も

得点はロボットから見た値 (勝てば +得点、負ければ -得点).
相手のモデルとロボットの先攻・後攻の組み合わせごとに、各作戦を同じ試合数で比べる.
"""

import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from envs.boccia_strategy import OPPONENTS, OBS_SIZE, BocciaStrategyEnv  # noqa: E402


def play(env, choose, games, seed):
    """choose(env, obs) → ('target', (x, y)) か ('action', a). 試合ごとの得点の配列を返す."""
    scores = []
    for g in range(games):
        obs, _ = env.reset(seed=seed + g)
        env.action_space.seed(seed + g)
        done, info = False, {}
        while not done:
            kind, value = choose(env, obs)
            step = env.step_target if kind == 'target' else env.step
            obs, _, done, _, info = step(value)
        scores.append(info['score'])
    return np.array(scores)


def load_policy(run_dir):
    from gymnasium.wrappers import TransformObservation
    from stable_baselines3 import PPO
    from stable_baselines3.common.vec_env import DummyVecEnv, VecNormalize
    model = PPO.load(run_dir / 'model.zip', device='cpu')
    obs_size = model.observation_space.shape[0]

    def make_env():
        env = BocciaStrategyEnv()
        if obs_size == OBS_SIZE - 1:
            # 先攻の情報を足す前に学習した作戦は、元の観測で動かす.
            return TransformObservation(env, lambda obs: obs[:-1], model.observation_space)
        return env

    norm = VecNormalize.load(run_dir / 'vecnormalize.pkl', DummyVecEnv([make_env]))
    norm.training = False

    def choose(env, obs):
        action, _ = model.predict(norm.normalize_obs(obs[:obs_size]), deterministic=True)
        if model.action_space.shape == (2,):
            # 投げ方を選ぶ前の作戦は、上投げで評価する.
            action = np.insert(action, 0, -1.0)
        return 'action', action
    return choose


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('run_dir', nargs='?', help='学習結果のフォルダ (mujoco/runs/strategy_<日時>)')
    parser.add_argument('--games', type=int, default=500)
    parser.add_argument('--seed', type=int, default=10_000)   # 学習で使わない乱数
    args = parser.parse_args()

    if args.games <= 0:
        parser.error('--games は 1 以上にしてください')
    policies = [
        ('ルールで狙う上投げ', lambda e, o: ('target', e.heuristic())),
        ('ランダム', lambda e, o: ('action', e.action_space.sample())),
    ]
    if args.run_dir:
        policies.append(('学習した作戦', load_policy(Path(args.run_dir))))
    print('相手 | ロボットの順番 | 作戦 | 平均得点 | 勝率 | 試合数')
    for opponent in OPPONENTS:
        for robot_first in (True, False):
            env = BocciaStrategyEnv(opponent=opponent, robot_first=robot_first)
            order = '先攻' if robot_first else '後攻'
            for name, choose in policies:
                scores = play(env, choose, args.games, args.seed)
                print(f'{opponent} | {order} | {name} | {scores.mean():+.2f} | '
                      f'{np.mean(scores > 0):.1%} | {len(scores)}')
            env.close()


if __name__ == '__main__':
    main()
