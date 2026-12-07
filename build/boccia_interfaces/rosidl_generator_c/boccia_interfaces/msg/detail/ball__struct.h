// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from boccia_interfaces:msg/Ball.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/msg/ball.h"


#ifndef BOCCIA_INTERFACES__MSG__DETAIL__BALL__STRUCT_H_
#define BOCCIA_INTERFACES__MSG__DETAIL__BALL__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

/// Constant 'TYPE_UNKNOWN'.
enum
{
  boccia_interfaces__msg__Ball__TYPE_UNKNOWN = 0
};

/// Constant 'TYPE_JACK'.
/**
  * ジャックボール (白)
 */
enum
{
  boccia_interfaces__msg__Ball__TYPE_JACK = 1
};

/// Constant 'TYPE_RED'.
/**
  * 赤チームのボール
 */
enum
{
  boccia_interfaces__msg__Ball__TYPE_RED = 2
};

/// Constant 'TYPE_BLUE'.
/**
  * 青チームのボール
 */
enum
{
  boccia_interfaces__msg__Ball__TYPE_BLUE = 3
};

// Include directives for member types
// Member 'position'
#include "geometry_msgs/msg/detail/point__struct.h"

/// Struct defined in msg/Ball in the package boccia_interfaces.
/**
  * 検出されたボール 1 個
  *
  * 種類は「色」で表す。どちらの色が自分のチームかは boccia_game 側で決める
  * (court.yaml の team_color)。段階 2 以降で相手チームを入れるときもこのまま使える。
 */
typedef struct boccia_interfaces__msg__Ball
{
  uint8_t type;
  /// 追跡用の番号。フレームをまたいで同じボールなら同じ番号にする (追跡しない場合は 0)
  uint32_t id;
  /// ボールの中心位置。座標系は BallArray の header.frame_id (通常は base_link)
  geometry_msgs__msg__Point position;
  /// 推定した直径 (分からなければ 0)
  float diameter;
  /// 検出の確からしさ 0.0〜1.0
  float confidence;
} boccia_interfaces__msg__Ball;

// Struct for a sequence of boccia_interfaces__msg__Ball.
typedef struct boccia_interfaces__msg__Ball__Sequence
{
  boccia_interfaces__msg__Ball * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__msg__Ball__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // BOCCIA_INTERFACES__MSG__DETAIL__BALL__STRUCT_H_
