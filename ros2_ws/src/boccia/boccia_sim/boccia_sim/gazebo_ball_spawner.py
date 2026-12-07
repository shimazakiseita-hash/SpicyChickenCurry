"""シナリオのボールを Gazebo に置く (置き終わったら終了する).

crane_x7_gazebo の crane_x7_with_table.launch.py を起動した状態で使う.
ワールドに最初からある木のブロック (wood_cube_5cm) はボールの位置と重なるので取り除く.
もう一度実行すると、前に置いたボールを消してから置き直す.

Gazebo の球の設定だけでは、接地中に回転と逆向きの一定の抵抗トルクをかけられない.
Hydrodynamics プラグインで回転の速さに比例する抵抗をかけ、止まるまでの距離を近づける.
並進には抵抗をかけない.

  ros2 run boccia_sim gazebo_ball_spawner --ros-args \
    -p scenario:=<scenario.yaml> -p court_config:=<court.yaml>

パラメータ:
  scenario, court_config: L0 と同じファイル
  world:            Gazebo のワールド名 (table.sdf は default)
  base_z_in_gazebo: Gazebo のワールド座標で見た base_link の高さ (crane_x7_with_table の -z)
  remove_models:    取り除くモデル名のリスト
  mass, friction:   ボールの質量 [kg] (0 なら court.yaml の値) と摩擦係数
  rolling_decay:    明示したときだけ使う回転の減衰率 [1/s]. 0 なら抵抗をかけない.
                    指定しないときは court.yaml の rolling_resistance から計算する.
"""

import subprocess

import rclpy
import yaml
from rclpy.node import Node
from rclpy.parameter import Parameter

COLORS = {'jack': '0.95 0.95 0.95 1', 'red': '0.85 0.1 0.1 1', 'blue': '0.1 0.2 0.85 1'}

BALL_SDF = """<sdf version="1.9"><model name="{name}"><link name="link">
<inertial><mass>{mass}</mass><inertia><ixx>{i}</ixx><iyy>{i}</iyy><izz>{i}</izz></inertia></inertial>
<collision name="collision"><geometry><sphere><radius>{r}</radius></sphere></geometry>
<surface><friction><ode><mu>{mu}</mu><mu2>{mu}</mu2></ode></friction></surface></collision>
<visual name="visual"><geometry><sphere><radius>{r}</radius></sphere></geometry>
<material><ambient>{color}</ambient><diffuse>{color}</diffuse></material></visual>
</link>
<plugin filename="gz-sim-hydrodynamics-system" name="gz::sim::systems::Hydrodynamics">
<link_name>link</link_name><xU>0</xU><yV>0</yV><zW>0</zW>
<kP>{rdamp}</kP><mQ>{rdamp}</mQ><nR>{rdamp}</nR>
<disable_coriolis>true</disable_coriolis><disable_added_mass>true</disable_added_mass>
</plugin></model></sdf>"""


class GazeboBallSpawner(Node):

    def __init__(self, node_name='gazebo_ball_spawner', **kwargs):
        # kwargs (parameter_overrides など) は、ほかのスクリプトから使うとき用
        super().__init__(node_name, **kwargs)
        for name, default in [
            ('scenario', ''), ('court_config', ''), ('world', 'default'),
            ('base_z_in_gazebo', 1.015), ('remove_models', ['wood_cube_5cm']),
            ('mass', 0.0), ('friction', 1.0), ('rolling_decay', Parameter.Type.DOUBLE),
        ]:
            self.declare_parameter(name, default)

    def gz_service(self, service, reqtype, req):
        cmd = ['gz', 'service', '-s', f'/world/{self.get_parameter("world").value}/{service}',
               '--reqtype', reqtype, '--reptype', 'gz.msgs.Boolean', '--timeout', '10000',
               '--req', req]
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        return 'data: true' in out.stdout

    def remove(self, name):
        return self.gz_service('remove', 'gz.msgs.Entity', f'name: "{name}" type: MODEL')

    def place(self, name, kind, x, y, court, drop_height=0.0):
        """置き場の中なら机に、それ以外なら床にボールを置く. 同じ名前があれば置き直す."""
        base_z = self.get_parameter('base_z_in_gazebo').value
        # 質量はパラメータで指定がなければ court.yaml の値を使う
        mass = self.get_parameter('mass').value or court['ball']['mass']
        mu = self.get_parameter('friction').value
        decay = self.get_parameter_or('rolling_decay').value
        if decay is None:
            # 距離 v / decay と v² / (2 × μ_r × g) の差 [m] の二乗を、
            # 0.3〜1.5 m/s で積分して最小にする. 1 / decay は v² と v³ の積分の比から求める.
            # 目標の距離に対する誤差は、0.3 m/s で約 +277%、1.5 m/s で約 -25%.
            v_min, v_max = 0.3, 1.5
            fit_speed = 3 * (v_max**4 - v_min**4) / (4 * (v_max**3 - v_min**3))
            decay = 2 * court['ball'].get('rolling_resistance', 0.02) * 9.81 / fit_speed
        r = court['ball']['jack_diameter' if kind == 'jack' else 'diameter'] / 2
        supply = court['supply_area']
        on_table = (supply['x_min'] <= x <= supply['x_max']
                    and supply['y_min'] <= y <= supply['y_max'])
        surface_z = 0.0 if on_table else court['court']['surface_z']
        z = surface_z + r + drop_height
        self.remove(name)
        # 接点まわりの慣性 (1.4 × 質量 × 半径²) に減衰率をかける.
        sdf = BALL_SDF.format(name=name, mass=mass, i=0.4 * mass * r * r, r=r, mu=mu,
                              rdamp=-decay * 1.4 * mass * r * r,
                              color=COLORS[kind]).replace('\n', '')  # 文字列内に改行は使えない
        # 面にめり込まないよう 1 mm 浮かせて置く
        req = (f"sdf: '{sdf}' name: \"{name}\" pose: {{position: "
               f"{{x: {x}, y: {y}, z: {z + base_z + 0.001}}}}}")
        return self.gz_service('create', 'gz.msgs.EntityFactory', req)

    def run(self):
        scenario_path = self.get_parameter('scenario').value
        court_path = self.get_parameter('court_config').value
        if not scenario_path or not court_path:
            raise RuntimeError('scenario と court_config パラメータにファイルのパスを指定してください')
        with open(scenario_path) as f:
            scenario = yaml.safe_load(f)
        with open(court_path) as f:
            court = yaml.safe_load(f)

        for name in self.get_parameter('remove_models').value:
            if name and self.remove(name):   # 空文字は「何も取り除かない」 (launch では空のリストを渡せないため)
                self.get_logger().info(f'{name} を取り除きました')

        for i, ball in enumerate(scenario['balls'], start=1):
            kind = ball['type']
            name = f'boccia_ball_{i}_{kind}'
            ok = self.place(name, kind, ball['x'], ball['y'], court)
            self.get_logger().info(f'{name} を ({ball["x"]}, {ball["y"]}) に置きました' if ok
                                   else f'{name} を置けませんでした')


def main():
    rclpy.init()
    node = GazeboBallSpawner()
    try:
        node.run()
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
