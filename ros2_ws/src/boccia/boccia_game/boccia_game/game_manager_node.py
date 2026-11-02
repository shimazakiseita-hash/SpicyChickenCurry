"""試合の進行役. どのボールをどこへ動かすかを決めて、MoveBall アクションに依頼する.

段階 1 の動き:
  サービス /boccia/play_once (std_srvs/Trigger) が呼ばれるたびに、
  自分のチームのボールを 1 個選び (selection.choose_ball)、
  パラメータ target_x, target_y (base_link 座標) の位置へ置く (mode: place) か押し出す (mode: push).
  アームの動作には 15 秒ほどかかるので、サービスは依頼を出したところで返事をし、
  結果はログに出す. 動作中に呼ばれたら断る.

  サービス /boccia/reset (std_srvs/Trigger) で「どのボールを動かしたか」の記録を消す.

  target_x, target_y, mode は動かしている途中でも変えられる:
    ros2 param set /game_manager target_x 0.30

段階 2 (mode: throw):
  ボール置き場 (court.yaml の supply) にある自分のボールを 1 個つかみ、ThrowBall (aim: true) で投げる.
  狙う位置は throw_target で決める:
    jack:  ジャックからロボット側へ jack_standoff だけ手前 (ジャックを弾かないため)
    param: target_x, target_y
  投げ方 (上投げ・下投げ、速さ、角度、向き) は move_ball_server が実測の表から決める.

1 試合 (サービス /boccia/play_game):
  ボール置き場 (court.yaml の supply_area) にある自分のボール (まだ投げていないボール) が
  無くなるまで、次をくり返す.
    1. 今のボールの位置 (/boccia/balls) から、狙う位置を決める (selection.choose_game_target)
       ジャックのロボット側 jack_standoff の点. 他のボールでふさがっていれば、ジャックのまわりを回して空いた点
    2. まだ投げていないボールのうち、根元に一番近いものを ThrowBall (aim: true) で投げる
    3. ボールが止まるまで game_settle_time 待ってから、次へ
  終わったら、ボッチャの得点 (相手の一番近いボールより内側にある自分のボールの数) をログに出す.
  /boccia/stop_game で途中で止める (投げている途中の 1 球は最後まで投げる).

手首のカメラのとき (use_look: true):
  投げるとコートが見えなくなるので、1 球ごとにサービス /boccia/look でアームが見に行き、
  その結果 (/boccia/seen_balls) で次を決める. false なら /boccia/balls をいつでも読める (固定カメラ・Gazebo).

今後は、投球パラメータを学習済みの方策から決めたりする予定.
"""

import rclpy
import yaml
from boccia_interfaces.action import MoveBall, ThrowBall
from boccia_interfaces.msg import Ball, BallArray
from rclpy.action import ActionClient
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile
from std_srvs.srv import Trigger

import math

from boccia_game.scoring import boccia_points, horizontal_distance
from boccia_game.selection import (choose_ball, choose_game_target, choose_supply_ball, find_jack,
                                   find_obstacle, throw_target, unplayed_balls)

STYLES = {'auto': ThrowBall.Goal.STYLE_AUTO, 'overhand': ThrowBall.Goal.STYLE_OVERHAND,
          'underhand': ThrowBall.Goal.STYLE_UNDERHAND}

MODES = {'place': MoveBall.Goal.MODE_PLACE, 'push': MoveBall.Goal.MODE_PUSH, 'throw': None}


class GameManagerNode(Node):

    def __init__(self):
        super().__init__('game_manager')
        # boccia_bringup/config/court.yaml のパス (launch ファイルから渡す)
        self.declare_parameter('court_config', '')
        self.declare_parameter('target_x', 0.35)
        self.declare_parameter('target_y', 0.0)
        self.declare_parameter('mode', 'place')   # place / push / throw
        # 手首のカメラ: 1 球ごとにアームが見に行く (/boccia/look の結果を使う)
        self.declare_parameter('use_look', False)
        # mode: throw のときの狙う位置 (jack: ジャックの手前 / param: target_x, target_y)
        self.declare_parameter('throw_target', 'jack')
        # ジャックを狙うとき、ジャックの中心からロボット側へどれだけ手前に落とすか [m] (ボールの直径くらい)
        self.declare_parameter('jack_standoff', 0.085)
        # ボール置き場 (supply) からこれ以内のボールを「置き場にある」とみなす [m]
        self.declare_parameter('supply_radius', 0.05)
        # 投げ方 (auto: サーバが選ぶ / overhand: 上投げだけ / underhand: 下投げだけ)
        self.declare_parameter('throw_style', 'auto')
        # 1 試合 (play_game) の設定
        #   投げたあと、ボールが止まって検出結果が新しくなるまで待つ時間 [s]
        self.declare_parameter('game_settle_time', 3.0)
        #   1 試合で投げる最大の回数 (失敗して同じボールを何度も投げ直すのを防ぐ)
        self.declare_parameter('game_max_turns', 6)
        #   狙う位置と他のボールの中心を、これだけ離す [m] (近いと落ちたボールが当たる. ボールの直径くらい)
        self.declare_parameter('game_clearance', 0.085)
        #   投げたボールが落ちてから止まるまでに転がる距離 [m] (この道筋に他のボールがある狙いは避ける)
        self.declare_parameter('throw_roll', 0.08)
        #   投げて届く距離 (根元から) [m]. boccia_manipulation/config/throw_table.yaml の範囲に合わせる
        self.declare_parameter('throw_min_reach', 0.22)
        self.declare_parameter('throw_max_reach', 0.54)
        #   コートの外のボールを拾いに行ける距離 (根元から) [m]
        self.declare_parameter('pick_max_reach', 0.50)
        # これより目標に近いボールは「もう置いてある」とみなして選ばない [m]
        self.declare_parameter('done_radius', 0.03)
        # 前に拾った位置からこれ以内のボールは「同じボール」とみなして選ばない [m]
        self.declare_parameter('same_ball_radius', 0.02)
        # 置く場所と他のボールの中心がこれより近いと断る [m]
        # ボールの直径 (75 mm) + 手の中でのボールの位置のずれ (Gazebo で ±1.5 cm ほど) の余裕.
        # (直径 43 mm のときに、中心どうし 5 cm で運んでいるボールがジャックに当たったことがある)
        # 手 (指) が当たるかどうかは move_ball_server が MoveIt で確かめる
        self.declare_parameter('place_clearance', 0.09)
        # 押し出しの道筋と他のボールの中心がこれより近いと、押している手で弾いてしまうので断る [m]
        self.declare_parameter('push_clearance', 0.095)
        # 押し出しのときに手が動く範囲 (move_ball.yaml の push_distance + push_standoff + push_contact_offset)
        self.declare_parameter('push_reach_behind', 0.13)

        court_config = self.get_parameter('court_config').value
        if not court_config:
            raise RuntimeError('court_config パラメータに court.yaml のパスを指定してください')
        with open(court_config) as f:
            self.court = yaml.safe_load(f)
        self.team_type = Ball.TYPE_RED if self.court['team_color'] == 'red' else Ball.TYPE_BLUE

        self.latest_balls = None
        self.picked_from = []   # これまでにボールを拾い上げた位置 (x, y)
        self.busy = False
        self.game = None         # 試合中なら {'turn': 何球目, 'failures': 続けて失敗した回数}
        self.turn_timer = None
        c = self.court['court']
        self.court_rect = (c['origin']['x'], c['origin']['x'] + c['length'],
                           c['origin']['y'], c['origin']['y'] + c['width'])
        a = self.court['supply_area']
        self.supply_rect = (a['x_min'], a['x_max'], a['y_min'], a['y_max'])
        self.use_look = self.get_parameter('use_look').value
        if self.use_look:
            self.create_subscription(
                BallArray, '/boccia/seen_balls', self.on_balls,
                QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL))
            self.look_client = self.create_client(Trigger, '/boccia/look')
        else:
            self.create_subscription(BallArray, '/boccia/balls', self.on_balls, 10)
        self.move_client = ActionClient(self, MoveBall, '/boccia/move_ball')
        self.throw_client = ActionClient(self, ThrowBall, '/boccia/throw_ball')
        self.create_service(Trigger, '/boccia/play_once', self.on_play_once)
        self.create_service(Trigger, '/boccia/reset', self.on_reset)
        self.create_service(Trigger, '/boccia/play_game', self.on_play_game)
        self.create_service(Trigger, '/boccia/stop_game', self.on_stop_game)
        self.get_logger().info(f'試合進行ノードを起動しました (自分の色: {self.court["team_color"]})')

    def on_balls(self, msg: BallArray):
        self.latest_balls = msg

    def on_reset(self, request, response):
        self.picked_from.clear()
        response.success = True
        response.message = '動かしたボールの記録を消しました'
        return response

    def on_play_once(self, request, response):
        response.success = False
        if self.busy or self.game is not None:
            response.message = 'アームが動作中か、試合中です。終わってから呼んでください'
            return response
        if self.latest_balls is None:
            response.message = 'ボールの検出結果をまだ受け取っていません'
            return response
        mode = self.get_parameter('mode').value
        if mode not in MODES:
            response.message = f'mode "{mode}" が不明です (place / push / throw)'
            return response
        if mode == 'throw':
            return self.throw_once(response)
        if not self.move_client.server_is_ready():
            response.message = 'MoveBall アクションサーバ (/boccia/move_ball) が起動していません'
            return response

        target = (self.get_parameter('target_x').value, self.get_parameter('target_y').value)
        ball = choose_ball(
            list(self.latest_balls.balls), self.team_type, target, self.picked_from,
            self.get_parameter('done_radius').value, self.get_parameter('same_ball_radius').value)
        if ball is None:
            response.message = '動かせる自分のボールがありません (/boccia/reset で記録を消せます)'
            return response

        clearance = self.get_parameter(f'{mode}_clearance').value
        obstacle = find_obstacle(list(self.latest_balls.balls), ball,
                                 self.hand_path(target, mode), clearance)
        if obstacle is not None:
            response.message = (f'目標の近くに他のボール (id {obstacle.id}, '
                                f'{obstacle.position.x:.3f}, {obstacle.position.y:.3f}) があり、'
                                f'{clearance * 100:.0f} cm 以内なので中止しました。目標を変えてください')
            return response

        goal = MoveBall.Goal()
        goal.ball = ball
        goal.target.x, goal.target.y = target
        goal.target_frame = self.latest_balls.header.frame_id
        goal.mode = MODES[mode]
        # 他のボールも渡す (アームが障害物として避け、指が当たらない手首の向きを選ぶ)
        goal.obstacles = [b for b in self.latest_balls.balls if b is not ball]
        self.busy = True
        self.picked_from.append((ball.position.x, ball.position.y))
        future = self.move_client.send_goal_async(goal)
        future.add_done_callback(self.on_goal_response)

        response.success = True
        response.message = (f'ボール id {ball.id} ({ball.position.x:.3f}, {ball.position.y:.3f}) を '
                            f'({target[0]:.3f}, {target[1]:.3f}) へ {mode} するよう依頼しました')
        self.get_logger().info(response.message)
        return response

    def throw_once(self, response):
        """ボール置き場のボールを 1 個、狙って投げる (mode: throw)."""
        if not self.throw_client.server_is_ready():
            response.message = 'ThrowBall アクションサーバ (/boccia/throw_ball) が起動していません'
            return response
        if self.get_parameter('throw_style').value not in STYLES:
            response.message = 'throw_style が不明です (auto / overhand / underhand)'
            return response
        balls = list(self.latest_balls.balls)
        supply = (self.court['supply']['x'], self.court['supply']['y'])
        ball = choose_supply_ball(balls, self.team_type, supply, self.get_parameter('supply_radius').value)
        if ball is None:
            response.message = f'ボール置き場 ({supply[0]:.2f}, {supply[1]:.2f}) に自分のボールがありません'
            return response
        how = self.get_parameter('throw_target').value
        if how == 'jack':
            jack = find_jack(balls)
            if jack is None:
                response.message = 'ジャックボールが見つかりません'
                return response
            target = throw_target((jack.position.x, jack.position.y),
                                  self.get_parameter('jack_standoff').value)
        elif how == 'param':
            target = (self.get_parameter('target_x').value, self.get_parameter('target_y').value)
        else:
            response.message = f'throw_target "{how}" が不明です (jack / param)'
            return response

        self.send_throw(ball, target, balls)
        response.success = True
        response.message = (f'ボール ({ball.position.x:.3f}, {ball.position.y:.3f}) を '
                            f'({target[0]:.3f}, {target[1]:.3f}) を狙って投げるよう依頼しました')
        self.get_logger().info(response.message)
        return response

    def send_throw(self, ball, target, balls):
        """ball を target を狙って投げるよう、ThrowBall で依頼する."""
        goal = ThrowBall.Goal()
        goal.ball = ball
        goal.obstacles = [b for b in balls if b is not ball]
        goal.aim = True
        goal.style = STYLES[self.get_parameter('throw_style').value]
        goal.target.x, goal.target.y = target
        self.busy = True
        future = self.throw_client.send_goal_async(goal)
        future.add_done_callback(self.on_goal_response)

    # ---- 1 試合 ----

    def on_play_game(self, request, response):
        response.success = False
        if self.busy or self.game is not None:
            response.message = 'アームが動作中か、試合中です'
        elif self.latest_balls is None and not self.use_look:
            response.message = 'ボールの検出結果をまだ受け取っていません'
        elif not self.throw_client.server_is_ready():
            response.message = 'ThrowBall アクションサーバ (/boccia/throw_ball) が起動していません'
        elif self.get_parameter('throw_style').value not in STYLES:
            response.message = 'throw_style が不明です (auto / overhand / underhand)'
        else:
            self.game = {'turn': 0, 'failures': 0}
            self.schedule_turn(0.1)
            response.success = True
            response.message = '試合を始めます (/boccia/stop_game で止める)'
            self.get_logger().info(response.message)
        return response

    def on_stop_game(self, request, response):
        response.success = self.game is not None
        response.message = '試合を止めます' if self.game else '試合中ではありません'
        if self.game is not None:
            self.finish_game('止めました')
        return response

    def schedule_turn(self, delay):
        """delay [s] 後に 1 回だけ game_turn を呼ぶ."""
        def fire():
            self.turn_timer.cancel()
            self.destroy_timer(self.turn_timer)
            self.turn_timer = None
            self.game_turn()
        self.turn_timer = self.create_timer(delay, fire)

    def game_turn(self):
        """試合の 1 球の始め. 手首のカメラなら、まず見に行く."""
        if self.game is None:
            return
        if not self.use_look:
            self.game_decide()
            return
        if not self.look_client.service_is_ready():
            self.finish_game('/boccia/look サービスが起動していません')
            return
        self.busy = True
        self.look_client.call_async(Trigger.Request()).add_done_callback(self.on_look_done)

    def on_look_done(self, future):
        self.busy = False
        if self.game is None:
            return
        result = future.result()
        if not result.success:
            self.finish_game(result.message)
            return
        self.get_logger().info(result.message)
        self.schedule_seen()

    def schedule_seen(self):
        """見た結果のトピックが届くのを少し待ってから、狙う位置を決める."""
        def fire():
            self.seen_timer.cancel()
            self.destroy_timer(self.seen_timer)
            self.game_decide()
        self.seen_timer = self.create_timer(0.3, fire)

    def game_decide(self):
        """狙う位置を決めて投げる. 投げるものが無ければ試合を終える."""
        if self.game is None:
            return
        balls = list(self.latest_balls.balls)
        jack = find_jack(balls)
        if jack is None:
            return self.finish_game('ジャックボールが見つかりません')
        left = unplayed_balls(balls, self.team_type, self.supply_rect,
                              self.get_parameter('pick_max_reach').value)
        names = {Ball.TYPE_JACK: 'ジャック', Ball.TYPE_RED: '赤', Ball.TYPE_BLUE: '青'}
        self.get_logger().info('見えているボール: ' + ', '.join(
            f'{names.get(b.type, "?")}({b.position.x:.3f}, {b.position.y:.3f})' for b in balls))
        if not left:
            return self.finish_game('自分のボールを全部投げました')
        if self.game['turn'] >= self.get_parameter('game_max_turns').value:
            return self.finish_game(f'{self.game["turn"]} 球投げたので終わります (game_max_turns)')
        if self.game['failures'] >= 2:
            return self.finish_game('2 回続けて投げられなかったので終わります')
        target = choose_game_target(
            (jack.position.x, jack.position.y), balls, self.get_parameter('jack_standoff').value,
            self.get_parameter('game_clearance').value, self.court_rect,
            (self.get_parameter('throw_min_reach').value, self.get_parameter('throw_max_reach').value),
            roll=self.get_parameter('throw_roll').value)
        if target is None:
            return self.finish_game('ジャックのまわりに狙える場所がありません')
        ball = left[0]
        self.game['turn'] += 1
        self.get_logger().info(
            f'[{self.game["turn"]} 球目] 残り {len(left)} 個. ボール ({ball.position.x:.3f}, '
            f'{ball.position.y:.3f}) をジャック ({jack.position.x:.3f}, {jack.position.y:.3f}) の近く '
            f'({target[0]:.3f}, {target[1]:.3f}) へ投げます')
        self.send_throw(ball, target, balls)

    def finish_game(self, reason):
        if self.turn_timer is not None:
            self.turn_timer.cancel()
            self.destroy_timer(self.turn_timer)
            self.turn_timer = None
        turns = self.game['turn'] if self.game else 0
        self.game = None
        balls = list(self.latest_balls.balls) if self.latest_balls else []
        jack = find_jack(balls)
        lines = [f'試合終了: {reason} ({turns} 球投げた)']
        if jack is not None:
            names = {Ball.TYPE_RED: '赤', Ball.TYPE_BLUE: '青'}
            on_court = sorted((horizontal_distance(jack, b), names.get(b.type, '?')) for b in balls
                              if b.type in names)
            lines += [f'  {name} ジャックまで {d * 100:.1f} cm' for d, name in on_court]
            lines.append(f'  得点 ({self.court["team_color"]}): {boccia_points(balls, self.team_type)}')
        self.get_logger().info('\n'.join(lines))

    def hand_path(self, target, mode):
        """置く・押し出すときに手が下りる道筋 (base_link 座標の折れ線)."""
        if mode != 'push':
            return [target]
        # 押し出しは「ロボットの根元 → 目標」の向きに、目標の手前から目標まで手を動かす
        norm = max(math.hypot(*target), 1e-6)
        back = self.get_parameter('push_reach_behind').value
        start = (target[0] - target[0] / norm * back, target[1] - target[1] / norm * back)
        return [start, target]

    def on_goal_response(self, future):
        handle = future.result()
        if not handle.accepted:
            self.get_logger().error('アームへの依頼 (MoveBall / ThrowBall) が断られました')
            self.busy = False
            if self.game is not None:
                self.finish_game('アームへの依頼が断られました')
            return
        handle.get_result_async().add_done_callback(self.on_result)

    def on_result(self, future):
        result = future.result().result
        if result.success:
            self.get_logger().info(f'動作が終わりました: {result.message}')
        else:
            self.get_logger().error(f'動作に失敗しました: {result.message}')
        self.busy = False
        if self.game is not None:   # 試合中: ボールが止まるのを待ってから次の 1 球
            self.game['failures'] = 0 if result.success else self.game['failures'] + 1
            self.schedule_turn(self.get_parameter('game_settle_time').value)


def main():
    rclpy.init()
    node = GameManagerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
