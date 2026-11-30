#!/usr/bin/env python3
"""作戦を比べる: 同じジャックの位置・同じばらつきの乱数で何試合もして、得点と勝率を出す.

使い方 (リポジトリのルートで):
    .venv/bin/python mujoco/eval_strategy.py                                   # 今の作戦とランダム
    .venv/bin/python mujoco/eval_strategy.py mujoco/runs/strategy_<日時>       # 学習した作戦も

得点はロボットから見た値 (勝てば +得点、負ければ -得点). 人のモデルは今の作戦で、ばらつきが大きい.
"""

import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from envs.boccia_strategy import BocciaStrategyEnv  # noqa: E402


def play(env, choose, games, seed):
    """choose(env, obs) → ('target', (x, y)) か ('action', a). 試合ごとの得点の配列を返す."""
    scores = []
    for g in range(games):
        obs, _ = env.reset(seed=seed + g)
        done, info = False, {}
        while not done:
            kind, value = choose(env, obs)
            step = env.step_target if kind == 'target' else env.step
            obs, _, done, _, info = step(value)
        scores.append(info['score'])
    return np.array(scores)


def summary(name, scores):
    print(f'{name:12s} 平均得点 {scores.mean():+.2f}   勝ち {np.mean(scores > 0) * 100:5.1f}%   '
          f'負け {np.mean(scores < 0) * 100:5.1f}%   引き分け {np.mean(scores == 0) * 100:5.1f}%   ({len(scores)} 試合)')


def load_policy(run_dir):
    from stable_baselines3 import PPO
    from stable_baselines3.common.vec_env import DummyVecEnv, VecNormalize
    model = PPO.load(run_dir / 'model.zip', device='cpu')
    norm = VecNormalize.load(run_dir / 'vecnormalize.pkl', DummyVecEnv([BocciaStrategyEnv]))
    norm.training = False

    def choose(env, obs):
        action, _ = model.predict(norm.normalize_obs(obs), deterministic=True)
        return 'action', action
    return choose


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('run_dir', nargs='?', help='学習結果のフォルダ (mujoco/runs/strategy_<日時>)')
    parser.add_argument('--games', type=int, default=500)
    parser.add_argument('--seed', type=int, default=10_000)   # 学習で使わない乱数
    args = parser.parse_args()

    env = BocciaStrategyEnv()
    summary('今の作戦', play(env, lambda e, o: ('target', e.heuristic()), args.games, args.seed))
    summary('ランダム', play(env, lambda e, o: ('action', e.action_space.sample()), args.games, args.seed))
    if args.run_dir:
        summary('学習した作戦', play(env, load_policy(Path(args.run_dir)), args.games, args.seed))


if __name__ == '__main__':
    main()
