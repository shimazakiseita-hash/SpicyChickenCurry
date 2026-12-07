// generated from rosidl_typesupport_fastrtps_c/resource/idl__rosidl_typesupport_fastrtps_c.h.em
// with input from boccia_interfaces:msg/BallArray.idl
// generated code does not contain a copyright notice
#ifndef BOCCIA_INTERFACES__MSG__DETAIL__BALL_ARRAY__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_
#define BOCCIA_INTERFACES__MSG__DETAIL__BALL_ARRAY__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_


#include <stddef.h>
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_interface/macros.h"
#include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "boccia_interfaces/msg/detail/ball_array__struct.h"
#include "fastcdr/Cdr.h"

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_boccia_interfaces__msg__BallArray(
  const boccia_interfaces__msg__BallArray * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_boccia_interfaces__msg__BallArray(
  eprosima::fastcdr::Cdr &,
  boccia_interfaces__msg__BallArray * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_boccia_interfaces__msg__BallArray(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_boccia_interfaces__msg__BallArray(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_key_boccia_interfaces__msg__BallArray(
  const boccia_interfaces__msg__BallArray * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_key_boccia_interfaces__msg__BallArray(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_key_boccia_interfaces__msg__BallArray(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool has_buffer_fields_boccia_interfaces__msg__BallArray();

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, msg, BallArray)();

#ifdef __cplusplus
}
#endif

#endif  // BOCCIA_INTERFACES__MSG__DETAIL__BALL_ARRAY__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_
