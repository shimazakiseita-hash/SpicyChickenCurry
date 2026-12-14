"""ミニボッチャの作戦 (どの投げ方でどこに投げるか) を学習する環境. ロボット (赤) vs 人のモデル (青) の 1 エンド.

MuJoCo では床とボールだけを計算する (アームは入れない). 投げは「狙った位置に止まるように、
手前に落として転がす」と考え、狙いにばらつきを足す. ボールどうしの当たり・転がりは MuJoCo が計算する.

1 ステップ = ロボットの 1 球. 人の番は環境の中で人のモデルが投げる. ルールは match.py と同じ
(ジャックから遠い側が次を投げる. 片方が投げ終わったら、もう片方が残りを全部投げる).

行動 (3 次元、-1〜1):
  [0] 投げ方: -1〜1 を 3 等分して、上投げ、下投げ、サイドスロー
  [1] 向き: ジャックから見た角度. 0 = ロボットの側、±1 = ±180° (ジャックの奥)
  [2] 距離: ジャックの中心から 0〜MAX_OFFSET [m]. 0 ならジャックに当てにいく
観測 (OBS_SIZE 次元): build_observation を参照. 位置は base_link 座標 [m]
報酬: 試合が終わったときに、勝てば +得点、負ければ -得点.
      shaping=True のときだけ、途中の距離の差の変化も報酬に足す.

寸法 (コート、ボール、置き場) は ROS と同じ court.yaml から読む.
ROS の狙いの決め方 (selection.choose_game_target) を heuristic_target に使い、学習した方策と比べる.
"""

from dataclasses import dataclass, replace
from pathlib import Path

import gymnasium as gym
import mujoco
import numpy as np
import yaml

COURT_YAML = Path(__file__).resolve().parents[2] / 'ros2_ws/src/boccia/boccia_bringup/config/court.yaml'

JACK, RED, BLUE = 0, 1, 2
with COURT_YAML.open() as f:
    BALLS_PER_SIDE = yaml.safe_load(f)['balls_per_team']
MAX_OFFSET = 0.15          # 行動の距離の最大 [m] (ジャックの中心から)
THROW_STYLES = ('overhand', 'pendulum', 'sidearm')
STYLE_BOUNDS = (-1 / 3, 1 / 3)
ACTION_SIZE = 3
OBS_SIZE = 5 + 2 * BALLS_PER_SIDE * 3
OPPONENTS = ('heuristic', 'jack', 'random')
TIMESTEP = 0.002
SETTLE_SPEED = 0.002       # これより遅くなったら止まったとみなす [m/s]
MAX_SETTLE_TIME = 4.0      # 1 球ごとに計算する最大の時間 [s]


@dataclass
class ThrowModel:
    """投げのばらつき. 狙った位置に止まるように、roll [m] 手前に落として転がす."""

    roll: float = 0.30
    sigma: float = 0.03           # 止まる位置の前後の標準偏差 [m]
    sigma_side: float | None = None  # 左右の標準偏差 [m] (指定しなければ前後と同じ)
    reach: tuple[float, float] | None = None  # 根元から止まる位置までの距離 [m]
    short_prob: float = 0.0
    short: float = 0.045
    release_side: float = 0.0    # 根元から離す点までの距離 [m] (サイドスロー. 投げる向きの右横で離す)


# docs/data/sim_desk_{overhand,pendulum,sidearm}_20261207.csv の成功した投球から計算.
# 届く範囲は final の原点からの距離の最小・最大、roll は |final - landing| の平均.
# σ は同じ speed / release_tilt / lead / direction の平均を引き、
# 投げた方向とその左に分けた残差の標準偏差. サイドスローの離す距離は predicted の横成分の大きさ.
# 実機 (docs/data/real_desk_*_20261207.csv) は各条件 1 回. 確認できた最遠の距離は
# 上投げ 0.90 m、下投げ 0.45 m、サイドスロー約 1.11 m.
ROBOT_THROWS = {
    'overhand': ThrowModel(roll=0.404452, sigma=0.049605, sigma_side=0.005808,
                           reach=(0.508721, 1.526456)),
    'pendulum': ThrowModel(roll=0.310630, sigma=0.014088, sigma_side=0.008767,
                           reach=(0.661280, 0.970335)),
    'sidearm': ThrowModel(roll=0.501329, sigma=0.117472, sigma_side=0.098829,
                          reach=(0.909569, 1.589909), release_side=0.589460),
}
HUMAN_THROW = ThrowModel()  # 人は床に立って投げる.


def load_court(path=COURT_YAML):
    with open(path) as f:
        c = yaml.safe_load(f)
    court = c['court']
    return {
        'rect': (court['origin']['x'], court['origin']['x'] + court['length'],
                 court['origin']['y'], court['origin']['y'] + court['width']),
        'surface_z': court['surface_z'],
        'supply': (c['supply']['x'], c['supply']['y']),
        'radius': c['ball']['diameter'] / 2,
        'jack_radius': c['ball']['jack_diameter'] / 2,
        'mass': c['ball']['mass'],
        'rolling_resistance': c['ball'].get('rolling_resistance', 0.02),
    }


def build_model(court, rolling_friction):
    """床の平面と、置き場に並べたジャックと両チームのボールの MuJoCo モデル."""
    r, rj, m = court['radius'], court['jack_radius'], court['mass']
    resistance = court.get('rolling_resistance', 0.02)
    floor_z = court['surface_z']
    sx, sy = court['supply']
    spacing = max(0.09, 2 * max(r, rj) + 0.01)
    floor_friction = resistance * r if rolling_friction is None else rolling_friction
    contacts = []
    balls = []
    for i in range(1 + 2 * BALLS_PER_SIDE):
        radius = rj if i == 0 else r
        friction = rolling_friction
        if friction is None:
            friction = resistance * radius
            # 接点まわりの慣性は 1.4 × 質量 × 半径². 床の接点でだけ
            # トルクを 1.4 倍にして、減速を μ_r × g に合わせる.
            contacts.append(f'<pair geom1="floor" geom2="ball{i}" condim="6" '
                            f'friction="0.6 0.6 0.005 {1.4 * friction} {1.4 * friction}"/>')
        rgba = ['1 1 1 1', '0.85 0.1 0.1 1', '0.1 0.2 0.85 1'][0 if i == 0 else (1 if i <= BALLS_PER_SIDE else 2)]
        x = sx if i == JACK else sx + ((i - 1) % BALLS_PER_SIDE - 1) * spacing
        row = -1 if i == JACK else (i - 1) // BALLS_PER_SIDE
        y = sy + row * spacing
        balls.append(f'''
    <body name="ball{i}" pos="{x} {y} {floor_z + radius}">
      <freejoint/>
      <geom name="ball{i}" type="sphere" size="{radius}" mass="{m}" rgba="{rgba}" condim="6"
            friction="0.6 0.005 {friction}"/>
    </body>''')
    return f'''
<mujoco model="boccia_strategy">
  <!-- cone="elliptic": 摩擦がどの向きにも同じになる (初期設定の pyramidal だと、斜めに転がすと横に曲がった) -->
  <option timestep="{TIMESTEP}" gravity="0 0 -9.81" cone="elliptic"/>
  <worldbody>
    <geom name="floor" type="plane" pos="0 0 {floor_z}" size="5 5 0.1" condim="6" friction="0.6 0.005 {floor_friction}"/>
    {''.join(balls)}
  </worldbody>
  <contact>{''.join(contacts)}</contact>
</mujoco>'''


def next_thrower(robot_best, human_best, robot_left, human_left, last, first='robot',
                 tie_tolerance=0.015):
    """次に投げる側 ('robot' / 'human' / None). match.py と同じルール."""
    if robot_left <= 0 and human_left <= 0:
        return None
    if robot_left <= 0:
        return 'human'
    if human_left <= 0:
        return 'robot'
    if last is None:
        return first
    if np.isinf(robot_best) and np.isinf(human_best):
        return 'human' if last == 'robot' else 'robot'
    if abs(robot_best - human_best) <= tie_tolerance:
        return last
    if robot_best > human_best:
        return 'robot'
    if human_best > robot_best:
        return 'human'
    return last


def heuristic_target(jack, others, court, standoff=0.085, clearance=0.085, roll=0.08,
                     reach=(0.0, np.inf), margin=0.04):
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

    def __init__(self, robot_throws=None, human_throw=HUMAN_THROW, shaping=False,
                 rolling_friction=None, court=None, seed=None, opponent='mixed',
                 robot_first=None, tie_tolerance=0.015):
        self.court = court or load_court()
        self.robot_throws = ROBOT_THROWS if robot_throws is None else robot_throws
        self.human_throw = human_throw
        self.shaping = shaping
        if opponent not in (*OPPONENTS, 'mixed'):
            raise ValueError(f'相手のモデルが見つかりません: {opponent}')
        self.opponent = opponent
        self.robot_first = robot_first
        self.tie_tolerance = tie_tolerance
        self.model = mujoco.MjModel.from_xml_string(build_model(self.court, rolling_friction))
        self.data = mujoco.MjData(self.model)
        self.action_space = gym.spaces.Box(-1.0, 1.0, (ACTION_SIZE,), np.float32)
        self.observation_space = gym.spaces.Box(-np.inf, np.inf, (OBS_SIZE,), np.float32)
        self._seed_rngs(seed)

    def _seed_rngs(self, seed):
        self.robot_rng, self.human_rng, self.jack_rng = (
            np.random.default_rng(child) for child in np.random.SeedSequence(seed).spawn(3))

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
        target = np.asarray(target, float)
        distance = np.linalg.norm(target)
        angle = np.arctan2(target[1], target[0])
        if model.release_side:
            # 離す点と投げる向きは直角. 狙いが接線の先に来る向きを求める.
            # ROS (targeting.sidearm_tangent、move_ball_server.sidearm_release) と同じく、根元の右横で離して左寄りに投げる
            # (反時計回りに振るので、手は右横で前を向く)
            angle += np.arcsin(model.release_side / distance)
        direction = np.array([np.cos(angle), np.sin(angle)])
        side = np.array([-direction[1], direction[0]])
        rng = self.robot_rng if team == RED else self.human_rng
        sigma_side = model.sigma if model.sigma_side is None else model.sigma_side
        offset = rng.normal(0, [model.sigma, sigma_side])
        if rng.random() < model.short_prob:
            offset[0] -= model.short
        rest = target + direction * offset[0] + side * offset[1]      # 止まるはずの位置
        land = rest - direction * model.roll
        # 手前にずらす線上で、ほかのボールと重なる区間を求める.
        blocked = []
        for other in (JACK, *self.thrown[RED], *self.thrown[BLUE]):
            radius = self.court['jack_radius' if other == JACK else 'radius']
            clearance = self.court['radius'] + radius + 1e-9
            delta = land - self.ball_pos(other)[:2]
            across = np.dot(delta, side)
            if abs(across) < clearance:
                along = np.dot(delta, direction)
                half = np.sqrt(clearance**2 - across**2)
                blocked.append((along - half, along + half))
        shift = 0.0
        for start, end in sorted(blocked):
            if start < shift < end:
                shift = end
        self.thrown[team].append(i)
        if shift and direction[0] > 0:
            edge = max(0.0, (land[0] - self.court['rect'][0]) / direction[0])
            shift = min(shift, edge)
        if any(start < shift < end - 1e-10 for start, end in blocked):
            # 手前の端にも置けないときは、場外の球として数える.
            return
        land -= direction * shift
        # 何も無ければ rest に止まる速さで転がす (速さは転がる距離から、あらかじめ測った関係で決める)
        speed = self.speed_for_roll(model.roll + shift)
        self.set_ball(i, (*land, self.court['surface_z'] + self.court['radius'] + 0.002), (*(direction * speed), 0.0))
        self.settle()

    def speed_for_roll(self, roll):
        """roll [m] 転がって止まる初めの速さ (calibrate_rolling で測った表を補間する)."""
        return float(np.interp(roll, self.roll_table[1], self.roll_table[0]))

    def calibrate_rolling(self):
        """何も無い床で、初めの速さと転がる距離の関係を測って、speed_for_roll の係数を決める."""
        speeds = np.arange(1, 41) * 0.05
        rolls = []
        for v in speeds:
            mujoco.mj_resetData(self.model, self.data)
            self.thrown = {RED: [], BLUE: []}
            self.set_ball(1, (0.2, 0.0, self.court['surface_z'] + self.court['radius'] + 0.002), (v, 0.0, 0.0))
            self.settle()
            rolls.append(self.ball_pos(1)[0] - 0.2)
        self.roll_table = (speeds, np.maximum.accumulate(np.array(rolls)))   # 補間のため単調にする
        return self.roll_table

    # ---- Gymnasium ----

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        if seed is not None:
            self._seed_rngs(seed)
        if not hasattr(self, 'roll_table'):
            self.calibrate_rolling()
        mujoco.mj_resetData(self.model, self.data)
        x0, x1, y0, y1 = self.court['rect']
        jack = (self.jack_rng.uniform(x0 + 0.10, x1 - 0.08), self.jack_rng.uniform(y0 + 0.10, y1 - 0.10))
        self.set_ball(0, (*jack, self.court['surface_z'] + self.court['jack_radius']))
        mujoco.mj_forward(self.model, self.data)
        self.thrown = {RED: [], BLUE: []}
        self.last = None
        random_first = bool(self.human_rng.integers(2))
        robot_first = random_first if self.robot_first is None else self.robot_first
        self.first = 'robot' if robot_first else 'human'
        self.match_opponent = self.opponent
        self.match_human_throw = self.human_throw
        if self.opponent == 'mixed':
            self.match_opponent = self.human_rng.choice(OPPONENTS)
            self.match_human_throw = replace(self.human_throw, sigma=self.human_rng.uniform(0.02, 0.05))
        self.play_until_robot_turn()
        self.margin = self.distance_margin()
        return self.observation(), {}

    def left(self, team):
        return BALLS_PER_SIDE - len(self.thrown[team])

    def who_next(self):
        if not self.on_court(self.ball_pos(JACK)):
            return None
        return next_thrower(self.best(RED), self.best(BLUE), self.left(RED), self.left(BLUE),
                            self.last, self.first, self.tie_tolerance)

    def play_until_robot_turn(self):
        """人のモデルの番を、ロボットの番が来るか試合が終わるまで進める."""
        while self.who_next() == 'human':
            jack = self.ball_pos(0)[:2]
            if self.match_opponent == 'heuristic':
                target = self.heuristic(human=True)
            elif self.match_opponent == 'jack':
                target = jack - jack / np.linalg.norm(jack) * 0.085
            else:
                target = jack + self.human_rng.uniform(-0.10, 0.10, 2)
            self.throw(BLUE, target, self.match_human_throw)
            self.last = 'human'

    def action_to_target(self, action):
        style = THROW_STYLES[np.searchsorted(STYLE_BOUNDS, float(action[0]), side='right')]
        jack = self.ball_pos(JACK)[:2]
        toward = np.arctan2(-jack[1], -jack[0])          # ジャックから見たロボットの向き
        angle = toward + float(np.clip(action[1], -1, 1)) * np.pi
        dist = (float(np.clip(action[2], -1, 1)) + 1) / 2 * MAX_OFFSET
        target = jack + dist * np.array([np.cos(angle), np.sin(angle)])
        return style, self.clip_target(target, style)

    def clip_target(self, target, style):
        target = np.asarray(target, dtype=float)
        distance = np.linalg.norm(target)
        reach = self.robot_throws[style].reach
        if distance == 0:
            return np.array([reach[0], 0.0])
        return target / distance * np.clip(distance, *reach)

    def step(self, action):
        style, target = self.action_to_target(action)
        return self.step_target(target, style)

    def heuristic(self, *, human=False):
        """ジャックのまわりで転がす線が空いている狙いを探す."""
        jack = self.ball_pos(JACK)[:2]
        others = [self.ball_pos(i)[:2] for t in (RED, BLUE) for i in self.thrown[t]]
        if human:
            return heuristic_target(jack, others, self.court)
        model = self.robot_throws['overhand']
        return heuristic_target(jack, others, self.court, roll=model.roll, reach=model.reach)

    def step_target(self, target, style='overhand'):
        """投げ方と狙う位置 (base_link) を直接指定して 1 球投げる."""
        reward = 0.0
        if self.who_next() is not None:
            self.throw(RED, self.clip_target(target, style), self.robot_throws[style])
            self.last = 'robot'
            self.play_until_robot_turn()
            if self.shaping and self.on_court(self.ball_pos(JACK)):
                margin = self.distance_margin()
                reward = margin - self.margin
                self.margin = margin
        done = self.who_next() is None
        info = {}
        if done:
            winner, points = self.result()
            score = points if winner == 'robot' else (-points if winner == 'human' else 0)
            reward += score
            info = {'score': score, 'win': winner == 'robot', 'lose': winner == 'human'}
        return self.observation(), float(reward), done, False, info

    def distance_margin(self):
        """一番近いボールの距離の差. プラスならロボットが勝っている."""
        robot, human = self.best(RED), self.best(BLUE)
        if robot == human:
            return 0.0
        return float(np.clip(human - robot, -0.3, 0.3))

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
        """ジャックの x, y、両チームの残り球の割合、ロボットと人の球、先攻の印の順.
        両チームに BALLS_PER_SIDE 個分の欄を取り、ジャックに近い順に (dx, dy, 1) を入れる.
        空いた欄は 0 で埋める. ロボットが先攻なら最後は 1、後攻なら 0.
        """
        jack = self.ball_pos(0)[:2]
        obs = [jack[0], jack[1], self.left(RED) / BALLS_PER_SIDE, self.left(BLUE) / BALLS_PER_SIDE]
        for team in (RED, BLUE):
            rel = sorted((p - jack for p in self.team_positions(team)), key=np.linalg.norm)
            for k in range(BALLS_PER_SIDE):
                obs += [*rel[k], 1.0] if k < len(rel) else [0.0, 0.0, 0.0]
        return np.array([*obs, float(self.first == 'robot')], np.float32)
