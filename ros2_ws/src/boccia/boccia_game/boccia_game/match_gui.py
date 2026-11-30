"""試合の操作と、ロボットが何を見て・どこを狙っているかを表示するウィンドウ (Tk).

  ros2 run boccia_game match_gui --ros-args -p court_config:=<court.yaml> -p use_look:=true

ボタン:
  試合開始 (/boccia/start_match)、人が投げた (/boccia/human_done)、見に行く (/boccia/look)、
  再開 (/boccia/match_resume)、投げたことにする (/boccia/match_count_throw)、
  試合を中断 (/boccia/stop_match)
表示:
  - 試合の状態 (/boccia/match_state、届くまでは /boccia/match_status)
  - コートを上から見た図: コート、ボール置き場、見えたボール (/boccia/seen_balls か /boccia/balls)、
    ロボットが狙う位置 (/boccia/match_target) と、落ちてから止まるまでの道筋 (throw_roll)
  - それぞれのチームの、ジャックまでの一番近い距離
  - 出来事の記録
Gazebo のとき (sim_place: true. use_look:=false なら初めから true):
  コートの図をクリックすると、その位置を /boccia/sim_place_ball に出す.
  gazebo_human_thrower がそこに人のボールを置くので、人が投げた代わりになる.

ROS は別のスレッドで回し、Tk の画面は 0.2 秒ごとに読み直す.
VS Code (snap 版) のターミナルから起動すると GUI が開かないことがあるので、普通のターミナルを使う.
"""

import json
import math
import threading
import tkinter as tk
from tkinter import messagebox, scrolledtext

import rclpy
import yaml
from boccia_interfaces.msg import Ball, BallArray
from geometry_msgs.msg import PointStamped
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile
from std_msgs.msg import String
from std_srvs.srv import Trigger

from boccia_game.match import closest_distance
from boccia_game.selection import inside_rect

LATCHED = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
COLORS = {Ball.TYPE_JACK: '#f5f5f5', Ball.TYPE_RED: '#d32f2f', Ball.TYPE_BLUE: '#1e5bd6'}
NAMES = {Ball.TYPE_JACK: '白', Ball.TYPE_RED: '赤', Ball.TYPE_BLUE: '青'}
# 図に入れる範囲 (base_link) [m]. 上が +x (ロボットの正面)、左が +y
X_RANGE = (-0.05, 0.65)
Y_RANGE = (-0.50, 0.35)
SCALE = 800          # 1 m あたりの画素
TARGET_COLOR = '#ff2bd6'
BUTTON_PHASES = {
    'start_match': ('idle', 'finished'),
    'human_done': ('running',),
    'look': ('idle', 'finished', 'paused'),
    'match_resume': ('paused',),
    'match_count_throw': ('paused',),
    'stop_match': ('running', 'paused'),
}


class GuiNode(Node):
    """ROS とのやり取り. 受け取ったものを属性に入れておき、Tk の側が読む."""

    def __init__(self):
        super().__init__('match_gui')
        self.declare_parameter('court_config', '')
        self.declare_parameter('use_look', True)
        self.declare_parameter('throw_roll', 0.08)
        self.declare_parameter('sim_place', not self.get_parameter('use_look').value)
        path = self.get_parameter('court_config').value
        if not path:
            raise RuntimeError('court_config パラメータに court.yaml のパスを指定してください')
        with open(path) as f:
            self.court = yaml.safe_load(f)
        self.balls = []
        self.status = ''
        self.match_state = None
        self.target = None
        self.events = []           # 画面に出す出来事 (Tk の側が取り出す)
        self.lock = threading.Lock()
        topic = '/boccia/seen_balls' if self.get_parameter('use_look').value else '/boccia/balls'
        qos = LATCHED if self.get_parameter('use_look').value else 10
        self.create_subscription(BallArray, topic, self.on_balls, qos)
        self.create_subscription(String, '/boccia/match_status', self.on_status, LATCHED)
        self.create_subscription(String, '/boccia/match_state', self.on_match_state, LATCHED)
        self.create_subscription(PointStamped, '/boccia/match_target', self.on_target, LATCHED)
        self.place_pub = self.create_publisher(PointStamped, '/boccia/sim_place_ball', 10)
        self.clients_ = {name: self.create_client(Trigger, f'/boccia/{name}')
                         for name in BUTTON_PHASES}

    def on_balls(self, msg):
        with self.lock:
            self.balls = list(msg.balls)

    def on_status(self, msg):
        with self.lock:
            self.status = msg.data
            self.events.append(msg.data)

    def on_target(self, msg):
        with self.lock:
            self.target = (msg.point.x, msg.point.y)

    def on_match_state(self, msg):
        try:
            state = json.loads(msg.data)
        except ValueError:
            return
        if isinstance(state, dict) and 'phase' in state:
            with self.lock:
                self.match_state = state

    def place(self, x, y):
        msg = PointStamped()
        msg.header.frame_id = 'base_link'
        msg.point.x, msg.point.y = x, y
        self.place_pub.publish(msg)
        with self.lock:
            self.events.append(f'Gazebo: ({x:.3f}, {y:.3f}) に人のボールを置きます')

    def call(self, name):
        client = self.clients_[name]
        if not client.service_is_ready():
            with self.lock:
                self.events.append(f'/boccia/{name} が見つかりません (起動していますか？)')
            return

        def done(future):
            result = future.result()
            with self.lock:
                self.events.append(f'{name}: {result.message}')
        client.call_async(Trigger.Request()).add_done_callback(done)


class MatchWindow:

    def __init__(self, node: GuiNode):
        self.node = node
        c = node.court['court']
        self.court_rect = (c['origin']['x'], c['origin']['x'] + c['length'],
                           c['origin']['y'], c['origin']['y'] + c['width'])
        a = node.court['supply_area']
        self.supply_rect = (a['x_min'], a['x_max'], a['y_min'], a['y_max'])
        self.radius = node.court['ball']['diameter'] / 2
        red = node.court['team_color'] == 'red'
        self.robot_type = Ball.TYPE_RED if red else Ball.TYPE_BLUE
        self.human_type = Ball.TYPE_BLUE if red else Ball.TYPE_RED

        self.root = tk.Tk()
        self.root.title('ミニボッチャ 試合')
        self.root.geometry('1240x680')
        court_panel = tk.Frame(self.root)
        court_panel.pack(side=tk.LEFT, anchor='n', padx=8, pady=8)
        panel = tk.Frame(self.root)
        panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8), pady=8)

        self.score = tk.Label(panel, font=('', 34, 'bold'))
        self.turn = tk.Label(panel, font=('', 26, 'bold'))
        self.remaining = tk.Label(panel, font=('', 21, 'bold'))
        self.summary = (self.score, self.turn, self.remaining)
        self.pause = tk.Label(panel, font=('', 16, 'bold'), bg='#a92513',
                              fg='white', wraplength=512, pady=8)
        self.reason = tk.Label(panel, font=('', 14), anchor='w',
                               justify=tk.LEFT, wraplength=512)
        self.status = tk.Label(panel, font=('', 16, 'bold'), anchor='w',
                               justify=tk.LEFT, wraplength=512)
        self.status.pack(fill=tk.X)
        self.distances = tk.Label(panel, font=('', 13), anchor='w')
        self.distances.pack(fill=tk.X)

        buttons = tk.Frame(panel)
        buttons.pack(fill=tk.X, pady=6)
        self.buttons = {}
        for i, (label, name) in enumerate((
            ('試合開始', 'start_match'), ('人が投げた', 'human_done'),
            ('見に行く', 'look'), ('試合を中断', 'stop_match'),
            ('再開', 'match_resume'), ('投げたことにする', 'match_count_throw'),
        )):
            button = tk.Button(buttons, text=label, font=('', 14),
                               command=lambda n=name: self.call(n))
            button.grid(row=i // 2, column=i % 2, sticky='ew', padx=2, pady=2)
            self.buttons[name] = button
        buttons.columnconfigure((0, 1), weight=1)

        width = int((Y_RANGE[1] - Y_RANGE[0]) * SCALE)
        height = int((X_RANGE[1] - X_RANGE[0]) * SCALE)
        self.canvas = tk.Canvas(court_panel, width=width, height=height, bg='#c8b89a')
        self.canvas.pack()
        if node.get_parameter('sim_place').value:
            self.canvas.bind('<Button-1>', self.on_click)
            tk.Label(court_panel, text='Gazebo: 図をクリックすると、そこに人のボールを置きます',
                     font=('', 11), fg='#555').pack()
        self.log = scrolledtext.ScrolledText(panel, width=1, height=6, font=('', 11))
        self.log.pack(fill=tk.BOTH, expand=True)
        self.refresh()

    @staticmethod
    def can_call(name, state):
        if state is None:
            return name not in ('match_resume', 'match_count_throw')
        return (state['phase'] in BUTTON_PHASES[name]
                and (name != 'human_done' or state.get('waiting_for') == 'human'))

    def call(self, name):
        with self.node.lock:
            if not self.can_call(name, self.node.match_state):
                return
        if name == 'stop_match' and not messagebox.askyesno(
            '試合を中断', '試合を中断しますか？', parent=self.root,
        ):
            return
        with self.node.lock:
            allowed = self.can_call(name, self.node.match_state)
        if allowed:
            self.node.call(name)

    def on_click(self, event):
        x = X_RANGE[1] - event.y / SCALE
        y = Y_RANGE[1] - event.x / SCALE
        self.node.place(x, y)

    def to_px(self, x, y):
        """base_link (x, y) → 画面の (u, v). 上が +x、左が +y."""
        return (Y_RANGE[1] - y) * SCALE, (X_RANGE[1] - x) * SCALE

    def rect(self, r, **kw):
        x0, x1, y0, y1 = r
        u0, v0 = self.to_px(x1, y1)
        u1, v1 = self.to_px(x0, y0)
        self.canvas.create_rectangle(u0, v0, u1, v1, **kw)

    def circle(self, x, y, r, **kw):
        u, v = self.to_px(x, y)
        pr = r * SCALE
        self.canvas.create_oval(u - pr, v - pr, u + pr, v + pr, **kw)

    def refresh(self):
        with self.node.lock:
            balls, status, target = list(self.node.balls), self.node.status, self.node.target
            state = self.node.match_state
            events, self.node.events = self.node.events, []
        for name, button in self.buttons.items():
            button.config(state=tk.NORMAL if self.can_call(name, state) else tk.DISABLED)
        if state is not None:
            self.show_match_state(state)
            status = state.get('message', status)
            target = state.get('target')
        self.status.config(text=status)
        for e in events:
            self.log.insert(tk.END, e + '\n')
            self.log.see(tk.END)
        robot_d = closest_distance(balls, self.robot_type, self.court_rect)
        human_d = closest_distance(balls, self.human_type, self.court_rect)
        fmt = lambda d: '-' if math.isinf(d) else f'{d * 100:.1f} cm'  # noqa: E731
        self.distances.config(text=f'ジャックまで一番近い: ロボット {fmt(robot_d)}   人 {fmt(human_d)}')
        self.draw(balls, target)
        self.root.after(200, self.refresh)

    def show_match_state(self, state):
        points = '●' * state.get('points', 0)
        leader = state.get('leader')
        robot = points if leader == 'robot' else ''
        human = points if leader == 'human' else ''
        self.score.config(text=f'ロボット {robot}  —  {human} 人')
        self.turn.config(text={'robot': 'ロボットの番', 'human': '人の番'}.get(
            state.get('turn'), ''))
        robot_left = '●' * state.get('robot_left', 0)
        human_left = '●' * state.get('human_left', 0)
        self.remaining.config(text=f'残り  ロボット {robot_left}  人 {human_left}')
        for label in self.summary:
            label.pack(fill=tk.X, before=self.status)
        if state['phase'] == 'paused':
            self.pause.config(text=state.get('pause_reason') or '一時停止')
            self.pause.pack(fill=tk.X, before=self.status, pady=4)
        else:
            self.pause.pack_forget()
        reason = state.get('target_reason')
        if reason:
            self.reason.config(text=f'狙いの理由  {reason}')
            self.reason.pack(fill=tk.X, before=self.status, pady=4)
        else:
            self.reason.pack_forget()

    def draw(self, balls, target):
        cv = self.canvas
        cv.delete('all')
        self.rect(self.court_rect, fill='#3f7f3f', outline='white', width=2)
        self.rect(self.supply_rect, fill='', outline='#555', dash=(4, 3))
        u, v = self.to_px(self.supply_rect[1], self.supply_rect[3])
        cv.create_text(u + 4, v + 4, text='ボール置き場', anchor='nw', fill='#333')
        self.circle(0.0, 0.0, 0.05, fill='#444', outline='')            # ロボットの根元
        u, v = self.to_px(0.0, 0.0)
        cv.create_text(u, v + 18, text='ロボット', fill='#222')
        if target is not None:
            x, y = target
            d = max(math.hypot(x, y), 1e-6)
            roll = self.node.get_parameter('throw_roll').value
            lu, lv = self.to_px(x - x / d * roll, y - y / d * roll)
            tu, tv = self.to_px(x, y)
            cv.create_line(lu, lv, tu, tv, fill=TARGET_COLOR, width=4, arrow=tk.LAST)
            self.circle(x, y, self.radius, outline=TARGET_COLOR, width=4, dash=(5, 3))
            cv.create_text(tu + 30, tv, text='狙い', fill=TARGET_COLOR, font=('', 12, 'bold'))
        jack = next((b for b in balls if b.type == Ball.TYPE_JACK), None)
        for b in balls:
            self.circle(b.position.x, b.position.y, self.radius,
                        fill=COLORS.get(b.type, 'gray'), outline='black')
            if jack is not None and b is not jack and inside_rect(b.position.x, b.position.y, self.court_rect):
                d = math.hypot(b.position.x - jack.position.x, b.position.y - jack.position.y)
                u, v = self.to_px(b.position.x, b.position.y)
                cv.create_text(u, v - self.radius * SCALE - 8, text=f'{d * 100:.0f} cm', font=('', 10))


def main():
    rclpy.init()
    node = GuiNode()
    threading.Thread(target=rclpy.spin, args=(node,), daemon=True).start()
    window = MatchWindow(node)
    try:
        window.root.mainloop()
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
