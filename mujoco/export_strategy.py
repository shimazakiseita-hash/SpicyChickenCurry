#!/usr/bin/env python3
"""学習した作戦を、numpy だけで使える npz に書き出す."""

import argparse
import pickle
from pathlib import Path

import numpy as np
import torch
from stable_baselines3 import PPO

from envs.boccia_strategy import (
    ACTION_SIZE, BALLS_PER_SIDE, MAX_OFFSET, OBS_SIZE, ROBOT_THROWS, STYLE_BOUNDS, THROW_STYLES,
)


def export_strategy(run_dir, path):
    policy = PPO.load(run_dir / 'model.zip', device='cpu').policy
    if policy.observation_space.shape != (OBS_SIZE,):
        raise ValueError(f'作戦の観測の次元が合いません: {policy.observation_space.shape[0]} 次元 '
                         f'(必要 {OBS_SIZE} 次元)。{BALLS_PER_SIDE} 球ずつで学習した作戦を指定してください')
    if policy.action_space.shape != (ACTION_SIZE,):
        raise ValueError('3 種類の投げ方で学習した作戦を指定してください')
    # 観測の正規化に使う値だけを読むので、環境は作らない.
    with (run_dir / 'vecnormalize.pkl').open('rb') as f:
        normalizer = pickle.load(f)

    layers = list(policy.mlp_extractor.policy_net)
    activation = policy.activation_fn.__name__
    if (activation not in ('Tanh', 'ReLU') or len(layers) % 2
            or any(not isinstance(layer, torch.nn.Linear) for layer in layers[::2])
            or any(type(layer) is not policy.activation_fn for layer in layers[1::2])
            or policy.squash_output):
        raise ValueError('この方策の層の組み合わせは書き出せません')

    arrays = {
        'activation': activation,
        'hidden_layers': len(layers) // 2,
        'obs_mean': normalizer.obs_rms.mean,
        'obs_var': normalizer.obs_rms.var,
        'obs_clip': normalizer.clip_obs,
        'obs_eps': normalizer.epsilon,
        'obs_size': OBS_SIZE,
        'max_offset': MAX_OFFSET,
        'styles': THROW_STYLES,
        'style_bounds': STYLE_BOUNDS,
        'reach': [ROBOT_THROWS[style].reach for style in THROW_STYLES],
        'run_name': run_dir.resolve().name,
        'config_json': (run_dir / 'config.json').read_text(encoding='utf-8'),
    }
    for i, layer in enumerate(layers[::2]):
        arrays[f'w{i}'] = layer.weight.detach().cpu().numpy()
        arrays[f'b{i}'] = layer.bias.detach().cpu().numpy()
    arrays['w_out'] = policy.action_net.weight.detach().cpu().numpy()
    arrays['b_out'] = policy.action_net.bias.detach().cpu().numpy()

    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez(path, **arrays)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('run_dir', type=Path)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    path = args.out if args.out is not None else args.run_dir / 'policy.npz'
    export_strategy(args.run_dir, path)
    print(f'{path} に作戦を書き出しました')


if __name__ == '__main__':
    main()
