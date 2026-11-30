"""ミニボッチャの作戦 (どこに投げるか) を学習する環境. ロボット (赤) vs 人のモデル (青) の 1 エンド.

MuJoCo では台とボールだけを計算する (アームは入れない). 投げは「狙った位置に止まるように、
手前に落として転がす」と考え、狙いにばらつきを足す. ボールどうしの当たり・転がりは MuJoCo が計算する.

1 ステップ = ロボットの 1 球. 人の番は環境の中で人のモデルが投げる. ルールは match.py と同じ
(ジャックから遠い側が次を投げる. 片方が投げ終わったら、もう片方が残りを全部投げる).

行動 (2 次元、-1〜1):
  [0] 向き: ジャックから見た角度. 0 = ロボットの側、±1 = ±180° (ジャックの奥)
  [1] 距離: ジャックの中心から 0〜MAX_OFFSET [m]. 0 ならジャックに当てにいく
観測 (OBS_SIZE 次元): build_observation を参照. 位置は base_link 座標 [m]
報酬: 試合が終わったときに、勝てば +得点、負ければ -得点.
      途中は、ロボットの一番近いボールと人の一番近いボールの距離の差が良くなった分を少しだけ出す (shaping)

寸法 (コート、ボール、置き場) は ROS と同じ court.yaml から読む.
今の ROS の作戦 (selection.choose_game_target) を heuristic_target として入れてあり、学習した方策と比べる.
"""

from dataclasses import dataclass
from pathlib import Path

import gymnasium as gym
import mujoco
import numpy as np
import yaml

COURT_YAML = Path(__file__).resolve().parents[2] / 'ros2_ws/src/boccia/boccia_bringup/config/court.yaml'

JACK, RED, BLUE = 0, 1, 2
BALLS_PER_SIDE = 3
MAX_OFFSET = 0.15          # 行動の距離の最大 [m] (ジャックの中心から)
OBS_SIZE = 4 + 2 * BALLS_PER_SIDE * 3
TIMESTEP = 0.002
SETTLE_SPEED = 0.002       # これより遅くなったら止まったとみなす [m/s]
MAX_SETTLE_TIME = 4.0      # 1 球ごとに計算する最大の時間 [s]


@dataclass
class ThrowModel:
    """投げのばらつき. 狙った位置に止まるように、roll [m] 手前に落として転がす."""

    roll: float = 0.06             # 落ちてから止まるまでに転がる距離 (Gazebo で 3〜8 cm)
    sigma: float = 0.008           # 止まる位置のばらつき (標準偏差) [m]
    short_prob: float = 0.3        # 「手前に落ちる」が起きる確率 (Gazebo の 75 mm: 3 回に 1 回)
    short: float = 0.045           # そのときに手前にずれる距離 [m]


ROBOT_THROW = ThrowModel()
HUMAN_THROW = ThrowModel(sigma=0.03, short_prob=0.0)   # 人のモデル: ばらつきが大きい


def load_court(path=COURT_YAML):
    with open(path) as f:
        c = yaml.safe_load(f)
    court = c['court']
    return {
        'rect': (court['origin']['x'], court['origin']['x'] + court['length'],
                 court['origin']['y'], court['origin']['y'] + court['width']),
        'radius': c['ball']['diameter'] / 2,
        'jack_radius': c['ball']['jack_diameter'] / 2,
        'mass': c['ball']['mass'],
    }


def build_model(court, rolling_friction):
    """台 (z = 0 の平面) とボール 7 個の MuJoCo モデル. 使わないボールはコートの外の遠くに置いておく."""
    r, rj, m = court['radius'], court['jack_radius'], court['mass']
    balls = []
    for i in range(1 + 2 * BALLS_PER_SIDE):
        radius = rj if i == 0 else r
        rgba = ['1 1 1 1', '0.85 0.1 0.1 1', '0.1 0.2 0.85 1'][0 if i == 0 else (1 if i <= BALLS_PER_SIDE else 2)]
        balls.append(f'''
    <body name="ball{i}" pos="{3 + i * 0.2} 3 {radius}">
      <freejoint/>
      <geom type="sphere" size="{radius}" mass="{m}" rgba="{rgba}" condim="6"
            friction="0.6 0.005 {rolling_friction}"/>
    </body>''')
    return f'''
<mujoco model="boccia_strategy">
  <!-- cone="elliptic": 摩擦がどの向きにも同じになる (初期設定の pyramidal だと、斜めに転がすと横に曲がった) -->
  <option timestep="{TIMESTEP}" gravity="0 0 -9.81" cone="elliptic"/>
  <worldbody>
    <geom name="table" type="plane" size="5 5 0.1" condim="6" friction="0.6 0.005 {rolling_friction}"/>
    {''.join(balls)}
  </worldbody>
</mujoco>'''


def next_thrower(robot_best, human_best, robot_left, human_left, last):
    """次に投げる側 ('robot' / 'human' / None). match.py の next_thrower と同じルール (ロボットが先攻)."""
    if robot_left <= 0 and human_left <= 0:
        return None
    if robot_left <= 0:
        return 'human'
    if human_left <= 0:
        return 'robot'
    if last is None:
        return 'robot'
    if np.isinf(robot_best) and np.isinf(human_best):
        return 'human' if last == 'robot' else 'robot'
    if robot_best > human_best:
        return 'robot'
    if human_best > robot_best:
        return 'human'
    return last


def heuristic_target(jack, others, court, standoff=0.085, clearance=0.085, roll=0.08,
                     reach=(0.22, 0.54), margin=0.04):
    """今の ROS の作戦 (boccia_game/selection.py の choose_game_target) と同じ選び方.

    ジャックのロボット側 standoff の点から、ジャックのまわりを回して空いた点を探す.
    others: 他のボールの位置 [(x, y), ...] (ジャックを除く). 見つからなければジャックの手前.
    """
    jx, jy = jack
    norm = max(np.hypot(jx, jy), 1e-6)
    toward = np.arctan2(-jy / norm, -jx / norm)
    x0, x1, y0, y1 = court['rect']
    for ring in (1.0, 1.5, 2.0):
        radius = standoff * ring
        for a in (0, 30, -30, 60, -60, 90, -90, 120, -120, 150, -150, 180):
            ang = toward + np.radians(a)
            x, y = jx + radius * np.cos(ang), jy + radius * np.sin(ang)
            if not (x0 + margin <= x <= x1 - margin and y0 + margin <= y <= y1 - margin):
                continue
            d = np.hypot(x, y)
            if not reach[0] <= d <= reach[1]:
                continue
            land = np.array([x - x / d * roll, y - y / d * roll])
            seg = np.array([x, y]) - land

            def seg_dist(p):
                t = np.clip(np.dot(np.asarray(p) - land, seg) / np.dot(seg, seg), 0, 1)
                return np.linalg.norm(np.asarray(p) - (land + t * seg))
            if seg_dist(jack) < standoff - 1e-6 or any(seg_dist(p) < clearance for p in others):
                continue
            return x, y
    return jx - jx / norm * standoff, jy - jy / norm * standoff


class BocciaStrategyEnv(gym.Env):
    metadata = {'render_modes': []}

    def __init__(self, robot_throw=ROBOT_THROW, human_throw=HUMAN_THROW, shaping=1.0,
                 rolling_friction=0.01, court=None, seed=None):
        self.court = court or load_court()
        self.robot_throw, self.human_throw = robot_throw, human_throw
        self.shaping = shaping
        self.model = mujoco.MjModel.from_xml_string(build_model(self.court, rolling_friction))
        self.data = mujoco.MjData(self.model)
        self.action_space = gym.spaces.Box(-1.0, 1.0, (2,), np.float32)
        self.observation_space = gym.spaces.Box(-np.inf, np.inf, (OBS_SIZE,), np.float32)
        self.rng = np.random.default_rng(seed)

    # ---- ボールの出し入れと物理 ----

    def ball_pos(self, i):
        return self.data.qpos[7 * i:7 * i + 3].copy()

    def set_ball(self, i, xyz, vel=(0.0, 0.0, 0.0)):
        q, v = 7 * i, 6 * i
        self.data.qpos[q:q + 3] = xyz
        self.data.qpos[q + 3:q + 7] = [1, 0, 0, 0]
        self.data.qvel[v:v + 6] = [*vel, 0, 0, 0]

    def settle(self):
        """全部のボールが止まるまで計算する."""
        steps = int(MAX_SETTLE_TIME / TIMESTEP)
        for k in range(steps):
            mujoco.mj_step(self.model, self.data)
            if k > 20 and k % 25 == 0 and np.max(np.abs(self.data.qvel)) < SETTLE_SPEED:
                break

    def on_court(self, xy):
        x0, x1, y0, y1 = self.court['rect']
        return x0 <= xy[0] <= x1 and y0 <= xy[1] <= y1

    def team_positions(self, team):
        """team の、投げたボールのうちコートの中にあるものの位置."""
        ids = self.thrown[team]
        return [self.ball_pos(i)[:2] for i in ids if self.on_court(self.ball_pos(i)[:2])]

    def best(self, team):
        jack = self.ball_pos(0)[:2]
        if not self.on_court(jack):
            return np.inf
        d = [np.linalg.norm(p - jack) for p in self.team_positions(team)]
        return min(d, default=np.inf)

    def throw(self, team, target, model: ThrowModel):
        """team のボールを、target に止まるように投げる (ばらつきあり)."""
        i = (1 if team == RED else 1 + BALLS_PER_SIDE) + len(self.thrown[team])
        self.thrown[team].append(i)
        target = np.asarray(target, float)
        direction = target / max(np.linalg.norm(target), 1e-6)       # 根元 → 狙い の向き
        side = np.array([-direction[1], direction[0]])
        offset = self.rng.normal(0, model.sigma, 2)
        if self.rng.random() < model.short_prob:
            offset[0] -= model.short
        rest = target + direction * offset[0] + side * offset[1]      # 止まるはずの位置
        land = rest - direction * model.roll
        # 何も無ければ rest に止まる速さで転がす (速さは転がる距離から、あらかじめ測った関係で決める)
        speed = self.speed_for_roll(model.roll)
        self.set_ball(i, (*land, self.court['radius'] + 0.002), (*(direction * speed), 0.0))
        self.settle()

    def speed_for_roll(self, roll):
        """roll [m] 転がって止まる初めの速さ (calibrate_rolling で測った表を補間する)."""
        return float(np.interp(roll, self.roll_table[1], self.roll_table[0]))

    def calibrate_rolling(self):
        """何も無い台で、初めの速さと転がる距離の関係を測って、speed_for_roll の係数を決める."""
        speeds = np.linspace(0.05, 1.2, 24)
        rolls = []
        for v in speeds:
            mujoco.mj_resetData(self.model, self.data)
            self.thrown = {RED: [], BLUE: []}
            self.set_ball(1, (0.2, 0.0, self.court['radius'] + 0.002), (v, 0.0, 0.0))
            self.settle()
            rolls.append(self.ball_pos(1)[0] - 0.2)
        self.roll_table = (speeds, np.maximum.accumulate(np.array(rolls)))   # 補間のため単調にする
        return self.roll_table

    # ---- Gymnasium ----

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        if seed is not None:
            self.rng = np.random.default_rng(seed)
        if not hasattr(self, 'roll_table'):
            self.calibrate_rolling()
        mujoco.mj_resetData(self.model, self.data)
        x0, x1, y0, y1 = self.court['rect']
        jack = (self.rng.uniform(x0 + 0.10, x1 - 0.08), self.rng.uniform(y0 + 0.10, y1 - 0.10))
        self.set_ball(0, (*jack, self.court['jack_radius']))
        mujoco.mj_forward(self.model, self.data)
        self.thrown = {RED: [], BLUE: []}
        self.last = None
        self.margin = 0.0
        self.play_until_robot_turn()
        return self.observation(), {}

    def left(self, team):
        return BALLS_PER_SIDE - len(self.thrown[team])

    def who_next(self):
        return next_thrower(self.best(RED), self.best(BLUE), self.left(RED), self.left(BLUE), self.last)

    def play_until_robot_turn(self):
        """人のモデルの番を、ロボットの番が来るか試合が終わるまで進める."""
        while self.who_next() == 'human':
            jack = self.ball_pos(0)[:2]
            others = [self.ball_pos(i)[:2] for t in (RED, BLUE) for i in self.thrown[t]]
            self.throw(BLUE, heuristic_target(jack, others, self.court), self.human_throw)
            self.last = 'human'

    def action_to_target(self, action):
        jack = self.ball_pos(0)[:2]
        toward = np.arctan2(-jack[1], -jack[0])          # ジャックから見たロボットの向き
        angle = toward + float(np.clip(action[0], -1, 1)) * np.pi
        dist = (float(np.clip(action[1], -1, 1)) + 1) / 2 * MAX_OFFSET
        target = jack + dist * np.array([np.cos(angle), np.sin(angle)])
        # 投げて届く範囲 (根元から 0.22〜0.54 m、ROS の throw_min_reach / throw_max_reach) に収める
        d = np.linalg.norm(target)
        return target / d * np.clip(d, 0.22, 0.54)

    def step(self, action):
        return self.step_target(self.action_to_target(action))

    def heuristic(self):
        """今の ROS の作戦で選んだ狙い (比べるとき用)."""
        jack = self.ball_pos(0)[:2]
        others = [self.ball_pos(i)[:2] for t in (RED, BLUE) for i in self.thrown[t]]
        return heuristic_target(jack, others, self.court)

    def step_target(self, target):
        """狙う位置 (base_link) を直接指定して 1 球投げる. 学習以外 (今の作戦との比較など) で使う."""
        self.throw(RED, target, self.robot_throw)
        self.last = 'robot'
        self.play_until_robot_turn()
        margin = self.best(BLUE) - self.best(RED)   # プラスならロボットが勝っている
        margin = float(np.clip(margin, -0.3, 0.3)) if np.isfinite(margin) else (0.3 if np.isfinite(self.best(RED)) else -0.3)
        reward = self.shaping * (margin - self.margin)
        self.margin = margin
        done = self.who_next() is None
        info = {}
        if done:
            winner, points = self.result()
            score = points if winner == 'robot' else (-points if winner == 'human' else 0)
            reward += score
            info = {'score': score, 'win': winner == 'robot', 'lose': winner == 'human'}
        return self.observation(), float(reward), done, False, info

    def result(self):
        """(勝った側, 得点). match.py の match_result と同じ."""
        jack = self.ball_pos(0)[:2]
        red = sorted(np.linalg.norm(p - jack) for p in self.team_positions(RED))
        blue = sorted(np.linalg.norm(p - jack) for p in self.team_positions(BLUE))
        rb, bb = (red[0] if red else np.inf), (blue[0] if blue else np.inf)
        if not self.on_court(jack) or rb == bb:
            return None, 0
        if rb < bb:
            return 'robot', sum(d < bb for d in red)
        return 'human', sum(d < rb for d in blue)

    def observation(self):
        """[ジャック x, y, ロボットの残り, 人の残り, ロボットのボール 3 個 (ジャックからの dx, dy, ある/なし),
            人のボール 3 個 (同じ)]. ボールはジャックに近い順. 無いところは 0."""
        jack = self.ball_pos(0)[:2]
        obs = [jack[0], jack[1], self.left(RED) / BALLS_PER_SIDE, self.left(BLUE) / BALLS_PER_SIDE]
        for team in (RED, BLUE):
            rel = sorted((p - jack for p in self.team_positions(team)), key=np.linalg.norm)
            for k in range(BALLS_PER_SIDE):
                obs += [*rel[k], 1.0] if k < len(rel) else [0.0, 0.0, 0.0]
        return np.array(obs, np.float32)
