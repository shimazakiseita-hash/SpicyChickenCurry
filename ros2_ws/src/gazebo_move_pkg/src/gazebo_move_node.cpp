#include <memory>
#include <rclcpp/rclcpp.hpp>
#include <moveit/move_group_interface/move_group_interface.h>
#include <geometry_msgs/msg/pose.h>
#include <tf2/LinearMath/Quaternion.hpp>

int main(int argc, char* argv[])
{
  rclcpp::init(argc, argv);
  auto const node = std::make_shared<rclcpp::Node>(
    "gazebo_move_node",
    rclcpp::NodeOptions().automatically_declare_parameters_from_overrides(true)
  );

  auto const logger = rclcpp::get_logger("gazebo_move_node");

  // MoveIt 2の非同期スピナー（状態更新を受信するために必須）
  rclcpp::executors::SingleThreadedExecutor executor;
  executor.add_node(node);
  std::thread([&executor]() { executor.spin(); }).detach();

  // "arm" の部分は、お使いのロボットのMoveItグループ名（例: "panda_arm" や "ur_arm" など）に変更してください
  static const std::string PLANNING_GROUP = "arm"; 
  moveit::planning_interface::MoveGroupInterface move_group(node, PLANNING_GROUP);

  // 目標姿勢（Pose）の設定
  geometry_msgs::msg::Pose target_pose;
  
  // 姿勢（クォータニオン）
  tf2::Quaternion q;
  q.setRPY(0.0, 3.14159, 0.0); // 180度下を向く設定（必要に応じて調整）
  target_pose.orientation.x = q.x();
  target_pose.orientation.y = q.y();
  target_pose.orientation.z = q.z();
  target_pose.orientation.w = q.w();

  // 位置（メートル単位：ロボットのベース座標系から見た手先位置）
  target_pose.position.x = 0.3;
  target_pose.position.y = 0.0;
  target_pose.position.z = 0.4;

  move_group.setPoseTarget(target_pose);

  // モーションプランニング（軌道計算）
  moveit::planning_interface::MoveGroupInterface::Plan my_plan;
  bool success = (move_group.plan(my_plan) == moveit::core::MoveItErrorCode::SUCCESS);

  // 実行（Gazeboのコントローラへ軌道を送信）
  if (success) {
    RCLCPP_INFO(logger, "Planning successful! Executing trajectory on Gazebo...");
    move_group.execute(my_plan);
  } else {
    RCLCPP_ERROR(logger, "Planning failed!");
  }

  rclcpp::shutdown();
  return 0;
}