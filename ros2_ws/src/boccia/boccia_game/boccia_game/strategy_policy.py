"""学習した作戦の観測と行動を numpy で計算する."""

import numpy as np

# 学習環境 (mujoco/envs/boccia_strategy.py) と同じ値.
BALLS_PER_SIDE = 6
OBS_SIZE = 5 + 2 * BALLS_PER_SIDE * 3
MAX_OFFSET = 0.15
LEGACY_REACH = (0.22, 0.54)
COURT_RECT = (0.60, 1.50, -0.50, 0.50)


def load_policy(path, *, balls_per_side=BALLS_PER_SIDE):
    expected = 5 + 2 * balls_per_side * 3
    with np.load(path, allow_pickle=False) as data:
        mean, var = data['obs_mean'], data['obs_var']
        if mean.shape != (expected,) or var.shape != (expected,):
            raise ValueError(f'作戦の観測の次元が合いません: {path} '
                             f'(平均 {mean.size} 次元、分散 {var.size} 次元、必要 {expected} 次元)。'
                             f'{balls_per_side} 球ずつで学習した作戦を指定してください')
        return dict(data)


def build_observation(jack_xy, robot_xys, human_xys, robot_left, human_left, robot_first,
                      *, court_rect=COURT_RECT, balls_per_side=BALLS_PER_SIDE):
    """コートの中のボールをジャックに近い順に入れ、空いた欄を 0 で埋める."""
    jack = np.asarray(jack_xy, dtype=float)
    obs = [*jack, robot_left / balls_per_side, human_left / balls_per_side]
    x0, x1, y0, y1 = court_rect
    for positions in (robot_xys, human_xys):
        rel = sorted((np.asarray((x, y), dtype=float) - jack
                      for x, y in positions if x0 <= x <= x1 and y0 <= y <= y1),
                     key=np.linalg.norm)
        for k in range(balls_per_side):
            obs += [*rel[k], 1.0] if k < len(rel) else [0.0, 0.0, 0.0]
    return np.array([*obs, float(robot_first)], dtype=np.float32)


def act(policy, obs):
    """観測から (投げ方, 狙う位置) を返す."""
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
    action = np.clip(policy['w_out'] @ x + policy['b_out'], -1, 1)
    jack = obs[:2]
    if action.shape == (2,):
        # 置いてある旧版の方策も、今までと同じ狙いにする.
        return 'overhand', _target(action, jack, policy.get('reach', LEGACY_REACH),
                                   float(policy.get('max_offset', MAX_OFFSET)))

    index = np.searchsorted(policy['style_bounds'], float(action[0]), side='right')
    style = str(policy['styles'][index])
    return style, _target(action[1:], jack, policy['reach'][index], float(policy['max_offset']))


def action_to_target(action, jack_xy):
    """従来の呼び出し方でも、act が決めた狙いを取り出せるようにする."""
    if isinstance(action, tuple) and isinstance(action[0], str):
        return action[1]
    return _target(action, jack_xy, LEGACY_REACH, MAX_OFFSET)


def _target(action, jack_xy, reach, max_offset):
    jack = np.asarray(jack_xy, dtype=float)
    toward = np.arctan2(-jack[1], -jack[0])
    angle = toward + float(np.clip(action[0], -1, 1)) * np.pi
    distance = (float(np.clip(action[1], -1, 1)) + 1) / 2 * max_offset
    target = jack + distance * np.array([np.cos(angle), np.sin(angle)])
    norm = np.linalg.norm(target)
    if norm == 0:
        return np.array([reach[0], 0.0])
    return target / norm * np.clip(norm, *reach)
