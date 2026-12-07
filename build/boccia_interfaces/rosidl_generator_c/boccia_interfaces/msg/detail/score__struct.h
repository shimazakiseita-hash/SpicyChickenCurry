// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from boccia_interfaces:msg/Score.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/msg/score.h"


#ifndef BOCCIA_INTERFACES__MSG__DETAIL__SCORE__STRUCT_H_
#define BOCCIA_INTERFACES__MSG__DETAIL__SCORE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.h"
// Member 'jack_position'
#include "geometry_msgs/msg/detail/point__struct.h"
// Member 'balls'
#include "boccia_interfaces/msg/detail/ball__struct.h"
// Member 'distances'
#include "rosidl_runtime_c/primitives_sequence.h"

/// Struct defined in msg/Score in the package boccia_interfaces.
/**
  * ジャックボールと各ボールの距離 (トピック /boccia/score)
  *
  * 段階 2 以降の「どれだけ近づけたか」の評価や、強化学習の報酬の元にする。
 */
typedef struct boccia_interfaces__msg__Score
{
  std_msgs__msg__Header header;
  /// ジャックボールが見つかっているか (false のときは以下の値は無効)
  bool jack_found;
  geometry_msgs__msg__Point jack_position;
  /// ジャック以外のボールと、それぞれのジャックまでの水平距離 (同じ順番)
  boccia_interfaces__msg__Ball__Sequence balls;
  rosidl_runtime_c__float__Sequence distances;
  /// ジャックに一番近いボールの種類 (Ball.TYPE_*)
  uint8_t closest_type;
} boccia_interfaces__msg__Score;

// Struct for a sequence of boccia_interfaces__msg__Score.
typedef struct boccia_interfaces__msg__Score__Sequence
{
  boccia_interfaces__msg__Score * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__msg__Score__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // BOCCIA_INTERFACES__MSG__DETAIL__SCORE__STRUCT_H_
