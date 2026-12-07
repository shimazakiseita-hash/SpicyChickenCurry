"""学習した作戦の観測と行動を numpy で計算する."""

import numpy as np

# 学習環境 (mujoco/envs/boccia_strategy.py) と同じ値.
BALLS_PER_SIDE = 3
OBS_SIZE = 23
MAX_OFFSET = 0.15
REACH = (0.22, 0.54)
COURT_RECT = (0.15, 0.55, -0.25, 0.25)


def load_policy(path):
    with np.load(path, allow_pickle=False) as data:
        return dict(data)


def build_observation(jack_xy, robot_xys, human_xys, robot_left, human_left, robot_first,
                      *, court_rect=COURT_RECT):
    """コートの中のボールをジャックに近い順に入れ、空いた欄を 0 で埋める."""
    jack = np.asarray(jack_xy, dtype=float)
    obs = [*jack, robot_left / BALLS_PER_SIDE, human_left / BALLS_PER_SIDE]
    x0, x1, y0, y1 = court_rect
    for positions in (robot_xys, human_xys):
        rel = sorted((np.asarray((x, y), dtype=float) - jack
                      for x, y in positions if x0 <= x <= x1 and y0 <= y <= y1),
                     key=np.linalg.norm)
        for k in range(BALLS_PER_SIDE):
            obs += [*rel[k], 1.0] if k < len(rel) else [0.0, 0.0, 0.0]
    return np.array([*obs, float(robot_first)], dtype=np.float32)


def act(policy, obs):
    """観測を正規化し、方策の平均を行動の範囲に収める."""
    x = (obs - policy['obs_mean']) / np.sqrt(policy['obs_var'] + policy['obs_eps'])
    x = np.clip(x, -policy['obs_clip'], policy['obs_clip']).astype(np.float32)
    activation = policy['activation'].item()
    for i in range(int(policy['hidden_layers'])):
        x = policy[f'w{i}'] @ x + policy[f'b{i}']
        if activation == 'Tanh':
            x = np.tanh(x)
        elif activation == 'ReLU':
            x = np.maximum(x, 0)
        else:
            raise ValueError(f'この活性化関数は使えません: {activation}')
    return np.clip(policy['w_out'] @ x + policy['b_out'], -1, 1)


def action_to_target(action, jack_xy):
    jack = np.asarray(jack_xy, dtype=float)
    toward = np.arctan2(-jack[1], -jack[0])
    angle = toward + float(np.clip(action[0], -1, 1)) * np.pi
    distance = (float(np.clip(action[1], -1, 1)) + 1) / 2 * MAX_OFFSET
    target = jack + distance * np.array([np.cos(angle), np.sin(angle)])
    reach = np.linalg.norm(target)
    if reach == 0:
        return np.array([REACH[0], 0.0])
    return target / reach * np.clip(reach, *REACH)
