# fix/ sakuya

設計製作論実習３の 「SpicyChickenCurry 」チームの下投げプログラム用のブランチです。

ロボットアーム CRANE-X7 を ROS 2 Lyrical で動かすためのワークスペースです。
MuJoCo で動作を学習し、Gazebo（シミュレーション）や実機で動かします。

## mainブランチとの差分
-throw_math
　投球速度と位置から角速度、各加速度を決定するプログラムを逆運動学を用いて実装
-moveball_server
  throw_mathから変数を受け取る関数を修正




