// generated from rosidl_typesupport_fastrtps_cpp/resource/idl__rosidl_typesupport_fastrtps_cpp.hpp.em
// with input from boccia_interfaces:msg/Score.idl
// generated code does not contain a copyright notice

#ifndef BOCCIA_INTERFACES__MSG__DETAIL__SCORE__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_
#define BOCCIA_INTERFACES__MSG__DETAIL__SCORE__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_

#include <cstddef>
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_interface/macros.h"
#include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_cpp__visibility_control.h"
#include "boccia_interfaces/msg/detail/score__struct.hpp"

#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-parameter"
# ifdef __clang__
#  pragma clang diagnostic ignored "-Wdeprecated-register"
#  pragma clang diagnostic ignored "-Wreturn-type-c-linkage"
# endif
#endif
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif

#include "fastcdr/Cdr.h"

namespace boccia_interfaces
{

namespace msg
{

namespace typesupport_fastrtps_cpp
{

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_boccia_interfaces
cdr_serialize(
  const boccia_interfaces::msg::Score & ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_boccia_interfaces
cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces::msg::Score & ros_message);

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_boccia_interfaces
get_serialized_size(
  const boccia_interfaces::msg::Score & ros_message,
  size_t current_alignment);

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_boccia_interfaces
max_serialized_size_Score(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_boccia_interfaces
cdr_serialize_key(
  const boccia_interfaces::msg::Score & ros_message,
  eprosima::fastcdr::Cdr &);

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_boccia_interfaces
get_serialized_size_key(
  const boccia_interfaces::msg::Score & ros_message,
  size_t current_alignment);

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_boccia_interfaces
max_serialized_size_key_Score(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_boccia_interfaces
has_buffer_fields_Score();

}  // namespace typesupport_fastrtps_cpp

}  // namespace msg

}  // namespace boccia_interfaces

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_boccia_interfaces
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, msg, Score)();

#ifdef __cplusplus
}
#endif

#endif  // BOCCIA_INTERFACES__MSG__DETAIL__SCORE__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_
