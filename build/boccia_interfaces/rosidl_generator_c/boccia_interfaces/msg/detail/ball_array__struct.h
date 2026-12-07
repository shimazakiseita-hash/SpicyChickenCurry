// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from boccia_interfaces:msg/BallArray.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/msg/ball_array.h"


#ifndef BOCCIA_INTERFACES__MSG__DETAIL__BALL_ARRAY__STRUCT_H_
#define BOCCIA_INTERFACES__MSG__DETAIL__BALL_ARRAY__STRUCT_H_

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
// Member 'balls'
#include "boccia_interfaces/msg/detail/ball__struct.h"

/// Struct defined in msg/BallArray in the package boccia_interfaces.
/**
  * ある時刻に検出されたボールの一覧 (トピック /boccia/balls)
  *
  * header.frame_id: ボール位置の座標系 (通常は base_link)
  * header.stamp:    元になったカメラ画像の時刻
 */
typedef struct boccia_interfaces__msg__BallArray
{
  std_msgs__msg__Header header;
  boccia_interfaces__msg__Ball__Sequence balls;
} boccia_interfaces__msg__BallArray;

// Struct for a sequence of boccia_interfaces__msg__BallArray.
typedef struct boccia_interfaces__msg__BallArray__Sequence
{
  boccia_interfaces__msg__BallArray * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__msg__BallArray__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // BOCCIA_INTERFACES__MSG__DETAIL__BALL_ARRAY__STRUCT_H_
