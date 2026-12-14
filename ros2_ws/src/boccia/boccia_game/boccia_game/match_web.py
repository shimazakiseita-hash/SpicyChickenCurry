"""試合の画面とコートの設定を HTTP で配る."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from threading import Thread

from ament_index_python.packages import get_package_share_directory
import rclpy
from rclpy.node import Node
import yaml


class MatchPageHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, config, directory):
        self.config = config
        super().__init__(*args, directory=directory)

    def do_GET(self):
        if self.path == '/config.json':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(self.config)))
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            self.wfile.write(self.config)
        else:
            super().do_GET()


class MatchWeb(Node):
    def __init__(self):
        super().__init__('match_web')
        path = self.declare_parameter('court_config', '').value
        use_look = self.declare_parameter('use_look', True).value
        sim_place = self.declare_parameter('sim_place', not use_look).value
        throw_roll = self.declare_parameter('throw_roll', 0.08).value
        port = self.declare_parameter('port', 8080).value
        public = self.declare_parameter('public', False).value
        rosbridge_port = self.declare_parameter('rosbridge_port', 9090).value
        if not path:
            raise RuntimeError('court_config パラメータに court.yaml のパスを指定してください')

        with open(path, encoding='utf-8') as stream:
            settings = yaml.safe_load(stream)
        court = settings['court']
        x, y = court['origin']['x'], court['origin']['y']
        supply = settings['supply_area']
        ball = settings['ball']
        config = {
            'court': [x, x + court['length'], y, y + court['width']],
            'supply': [supply['x_min'], supply['x_max'], supply['y_min'], supply['y_max']],
            'balls_per_team': settings.get('balls_per_team', 6),
            'ball_radius': ball['diameter'] / 2,
            'jack_radius': ball.get('jack_diameter', ball['diameter']) / 2,
            'robot_color': settings['team_color'],
            'use_look': use_look,
            'sim_place': sim_place,
            'throw_roll': throw_roll,
            'rosbridge_port': rosbridge_port,
        }

        web = Path(get_package_share_directory('boccia_game')) / 'web'
        handler = partial(MatchPageHandler, config=json.dumps(config).encode('utf-8'), directory=web)
        address = '0.0.0.0' if public else '127.0.0.1'
        self.server = ThreadingHTTPServer((address, port), handler)
        self.thread = Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.get_logger().info(f'試合の画面を開いてください: http://localhost:{self.server.server_port}/')

    def destroy_node(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        return super().destroy_node()


def main():
    rclpy.init()
    node = None
    try:
        node = MatchWeb()
        rclpy.spin(node)
    except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
        pass
    finally:
        if node is not None:
            node.destroy_node()
        rclpy.try_shutdown()
