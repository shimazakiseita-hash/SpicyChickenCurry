#!/usr/bin/env python3
"""ミニボッチャの作戦 (どの投げ方でどこに投げるか) を PPO で学習する.

使い方 (リポジトリのルートで):
    .venv/bin/python mujoco/train_strategy.py                 # 学習 (既定 50 万ステップ = 50 万球)
    .venv/bin/python mujoco/train_strategy.py --steps 100000  # 短く試す

結果は mujoco/runs/strategy_<日時>/ に保存される:
    model.zip          SB3 のモデル
    vecnormalize.pkl   観測の正規化パラメータ
    progress.csv       学習の経過 (strategy/score が 1 試合の平均得点、strategy/win_rate が勝率)
    config.json        学習の引数と git のコミット
学習のあと、ルールで狙う上投げと比べる:
    .venv/bin/python mujoco/eval_strategy.py mujoco/runs/strategy_<日時>
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import torch
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import BaseCallback
from stable_baselines3.common.env_util import make_vec_env
from stable_baselines3.common.logger import configure
from stable_baselines3.common.vec_env import SubprocVecEnv, VecNormalize

sys.path.insert(0, str(Path(__file__).resolve().parent))
from envs.boccia_strategy import BALLS_PER_SIDE, OBS_SIZE, OPPONENTS, THROW_STYLES, BocciaStrategyEnv  # noqa: E402

RUNS_DIR = Path(__file__).resolve().parent / 'runs'


class MatchStatsCallback(BaseCallback):
    """試合が終わるたびに、得点・勝ち負けを集めてログに出す."""

    def __init__(self):
        super().__init__()
        self.scores, self.wins = [], []

    def _on_step(self):
        for done, info in zip(self.locals['dones'], self.locals['infos']):
            if done and 'score' in info:
                self.scores.append(info['score'])
                self.wins.append(info['win'])
        return True

    def _on_rollout_end(self):
        if self.scores:
            self.logger.record('strategy/score', np.mean(self.scores))
            self.logger.record('strategy/win_rate', np.mean(self.wins))
            self.scores.clear()
            self.wins.clear()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--steps', type=int, default=500_000)
    parser.add_argument('--envs', type=int, default=8)
    parser.add_argument('--seed', type=int, default=0)
    parser.add_argument('--opponent', choices=(*OPPONENTS, 'mixed'), default='mixed')
    parser.add_argument('--shaping', action='store_true')
    args = parser.parse_args()

    run_dir = RUNS_DIR / f'strategy_{datetime.now():%Y%m%d_%H%M%S}'
    run_dir.mkdir(parents=True)
    try:
        commit = subprocess.check_output(
            ['git', 'rev-parse', 'HEAD'], cwd=RUNS_DIR.parent.parent,
            text=True, stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.CalledProcessError):
        commit = None
    config = {**vars(args), 'git_commit': commit, 'throw_styles': THROW_STYLES,
              'balls_per_team': BALLS_PER_SIDE, 'obs_size': OBS_SIZE}
    (run_dir / 'config.json').write_text(json.dumps(config, indent=2) + '\n')
    torch.set_num_threads(2)

    env = make_vec_env(
        BocciaStrategyEnv, n_envs=args.envs, seed=args.seed, vec_env_cls=SubprocVecEnv,
        vec_env_kwargs=dict(start_method='spawn'),
        env_kwargs=dict(opponent=args.opponent, shaping=args.shaping, robot_first=None))
    # 観測だけ正規化する.
    env = VecNormalize(env, norm_obs=True, norm_reward=False, clip_obs=10.0)

    model = PPO(
        'MlpPolicy', env,
        # 1 試合はロボットの球数ぶんのステップ と短いので、割引はほとんどしない
        n_steps=512, batch_size=1024, n_epochs=10,
        learning_rate=3e-4, gamma=0.99, gae_lambda=0.95, ent_coef=0.0,
        policy_kwargs=dict(net_arch=dict(pi=[128, 128], vf=[128, 128])),
        seed=args.seed, verbose=0,
    )
    model.set_logger(configure(str(run_dir), ['stdout', 'csv']))
    print(f'学習開始: {args.steps} steps, {args.envs} envs -> {run_dir}')
    model.learn(total_timesteps=args.steps, callback=MatchStatsCallback(), progress_bar=False)

    model.save(run_dir / 'model.zip')
    env.save(str(run_dir / 'vecnormalize.pkl'))
    env.close()
    print(f'保存しました: {run_dir}')


if __name__ == '__main__':
    main()
