// generated from rosidl_typesupport_fastrtps_c/resource/idl__type_support_c.cpp.em
// with input from boccia_interfaces:action/ThrowBall.idl
// generated code does not contain a copyright notice
#include "boccia_interfaces/action/detail/throw_ball__rosidl_typesupport_fastrtps_c.h"


#include <cassert>
#include <cstddef>
#include <limits>
#include <string>
#include "rosidl_typesupport_fastrtps_c/identifier.h"
#include "rosidl_typesupport_fastrtps_c/serialization_helpers.hpp"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
#include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "boccia_interfaces/action/detail/throw_ball__struct.h"
#include "boccia_interfaces/action/detail/throw_ball__functions.h"
#include "fastcdr/Cdr.h"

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

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

#include "boccia_interfaces/msg/detail/ball__functions.h"  // ball, obstacles
#include "geometry_msgs/msg/detail/point__functions.h"  // target

// forward declare type support functions

bool cdr_serialize_boccia_interfaces__msg__Ball(
  const boccia_interfaces__msg__Ball * ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool cdr_deserialize_boccia_interfaces__msg__Ball(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__msg__Ball * ros_message);

size_t get_serialized_size_boccia_interfaces__msg__Ball(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_boccia_interfaces__msg__Ball(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

bool cdr_serialize_key_boccia_interfaces__msg__Ball(
  const boccia_interfaces__msg__Ball * ros_message,
  eprosima::fastcdr::Cdr & cdr);

size_t get_serialized_size_key_boccia_interfaces__msg__Ball(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_key_boccia_interfaces__msg__Ball(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, msg, Ball)();

bool cdr_serialize_with_endpoint_boccia_interfaces__msg__Ball(
  const boccia_interfaces__msg__Ball * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool cdr_deserialize_with_endpoint_boccia_interfaces__msg__Ball(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__msg__Ball * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool has_buffer_fields_boccia_interfaces__msg__Ball();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_geometry_msgs__msg__Point(
  const geometry_msgs__msg__Point * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_geometry_msgs__msg__Point(
  eprosima::fastcdr::Cdr & cdr,
  geometry_msgs__msg__Point * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_geometry_msgs__msg__Point(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_geometry_msgs__msg__Point(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_key_geometry_msgs__msg__Point(
  const geometry_msgs__msg__Point * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_key_geometry_msgs__msg__Point(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_key_geometry_msgs__msg__Point(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, geometry_msgs, msg, Point)();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_with_endpoint_geometry_msgs__msg__Point(
  const geometry_msgs__msg__Point * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_with_endpoint_geometry_msgs__msg__Point(
  eprosima::fastcdr::Cdr & cdr,
  geometry_msgs__msg__Point * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool has_buffer_fields_geometry_msgs__msg__Point();


using _ThrowBall_Goal__ros_msg_type = boccia_interfaces__action__ThrowBall_Goal;


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_boccia_interfaces__action__ThrowBall_Goal(
  const boccia_interfaces__action__ThrowBall_Goal * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: ball
  {
    cdr_serialize_boccia_interfaces__msg__Ball(
      &ros_message->ball, cdr);
  }

  // Field name: obstacles
  {
    size_t size = ros_message->obstacles.size;
    auto array_ptr = ros_message->obstacles.data;
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_boccia_interfaces__msg__Ball(
        &array_ptr[i], cdr);
    }
  }

  // Field name: style
  {
    cdr << ros_message->style;
  }

  // Field name: aim
  {
    cdr << (ros_message->aim ? true : false);
  }

  // Field name: target
  {
    cdr_serialize_geometry_msgs__msg__Point(
      &ros_message->target, cdr);
  }

  // Field name: direction
  {
    cdr << ros_message->direction;
  }

  // Field name: swing_speed
  {
    cdr << ros_message->swing_speed;
  }

  // Field name: release_tilt
  {
    cdr << ros_message->release_tilt;
  }

  // Field name: release_lead
  {
    cdr << ros_message->release_lead;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_boccia_interfaces__action__ThrowBall_Goal(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_Goal * ros_message)
{
  // Field name: ball
  {
    cdr_deserialize_boccia_interfaces__msg__Ball(cdr, &ros_message->ball);
  }

  // Field name: obstacles
  {
    uint32_t cdrSize;
    cdr >> cdrSize;
    size_t size = static_cast<size_t>(cdrSize);

    // Check there are at least 'size' remaining bytes in the CDR stream before resizing
    auto old_state = cdr.get_state();
    bool correct_size = cdr.jump(size);
    cdr.set_state(old_state);
    if (!correct_size) {
      fprintf(stderr, "sequence size exceeds remaining buffer\n");
      return false;
    }

    if (ros_message->obstacles.data) {
      boccia_interfaces__msg__Ball__Sequence__fini(&ros_message->obstacles);
    }
    if (!boccia_interfaces__msg__Ball__Sequence__init(&ros_message->obstacles, size)) {
      fprintf(stderr, "failed to create array for field 'obstacles'");
      return false;
    }
    auto array_ptr = ros_message->obstacles.data;
    for (size_t i = 0; i < size; ++i) {
      cdr_deserialize_boccia_interfaces__msg__Ball(cdr, &array_ptr[i]);
    }
  }

  // Field name: style
  {
    cdr >> ros_message->style;
  }

  // Field name: aim
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->aim = tmp ? true : false;
  }

  // Field name: target
  {
    cdr_deserialize_geometry_msgs__msg__Point(cdr, &ros_message->target);
  }

  // Field name: direction
  {
    cdr >> ros_message->direction;
  }

  // Field name: swing_speed
  {
    cdr >> ros_message->swing_speed;
  }

  // Field name: release_tilt
  {
    cdr >> ros_message->release_tilt;
  }

  // Field name: release_lead
  {
    cdr >> ros_message->release_lead;
  }

  return true;
}  // NOLINT(readability/fn_size)


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_boccia_interfaces__action__ThrowBall_Goal(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_Goal__ros_msg_type * ros_message = static_cast<const _ThrowBall_Goal__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: ball
  current_alignment += get_serialized_size_boccia_interfaces__msg__Ball(
    &(ros_message->ball), current_alignment);

  // Field name: obstacles
  {
    size_t array_size = ros_message->obstacles.size;
    auto array_ptr = ros_message->obstacles.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_boccia_interfaces__msg__Ball(
        &array_ptr[index], current_alignment);
    }
  }

  // Field name: style
  {
    size_t item_size = sizeof(ros_message->style);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: aim
  {
    size_t item_size = sizeof(ros_message->aim);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: target
  current_alignment += get_serialized_size_geometry_msgs__msg__Point(
    &(ros_message->target), current_alignment);

  // Field name: direction
  {
    size_t item_size = sizeof(ros_message->direction);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: swing_speed
  {
    size_t item_size = sizeof(ros_message->swing_speed);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: release_tilt
  {
    size_t item_size = sizeof(ros_message->release_tilt);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: release_lead
  {
    size_t item_size = sizeof(ros_message->release_lead);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_boccia_interfaces__action__ThrowBall_Goal(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;

  // Field name: ball
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_boccia_interfaces__msg__Ball(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: obstacles
  {
    size_t array_size = 0;
    full_bounded = false;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_boccia_interfaces__msg__Ball(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: style
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: aim
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: target
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_geometry_msgs__msg__Point(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: direction
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: swing_speed
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: release_tilt
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: release_lead
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }


  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_Goal;
    is_plain =
      (
      offsetof(DataType, release_lead) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_Goal(
  const boccia_interfaces__action__ThrowBall_Goal * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: ball
  {
    cdr_serialize_key_boccia_interfaces__msg__Ball(
      &ros_message->ball, cdr);
  }

  // Field name: obstacles
  {
    size_t size = ros_message->obstacles.size;
    auto array_ptr = ros_message->obstacles.data;
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_key_boccia_interfaces__msg__Ball(
        &array_ptr[i], cdr);
    }
  }

  // Field name: style
  {
    cdr << ros_message->style;
  }

  // Field name: aim
  {
    cdr << (ros_message->aim ? true : false);
  }

  // Field name: target
  {
    cdr_serialize_key_geometry_msgs__msg__Point(
      &ros_message->target, cdr);
  }

  // Field name: direction
  {
    cdr << ros_message->direction;
  }

  // Field name: swing_speed
  {
    cdr << ros_message->swing_speed;
  }

  // Field name: release_tilt
  {
    cdr << ros_message->release_tilt;
  }

  // Field name: release_lead
  {
    cdr << ros_message->release_lead;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_Goal(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_Goal__ros_msg_type * ros_message = static_cast<const _ThrowBall_Goal__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;

  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: ball
  current_alignment += get_serialized_size_key_boccia_interfaces__msg__Ball(
    &(ros_message->ball), current_alignment);

  // Field name: obstacles
  {
    size_t array_size = ros_message->obstacles.size;
    auto array_ptr = ros_message->obstacles.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_key_boccia_interfaces__msg__Ball(
        &array_ptr[index], current_alignment);
    }
  }

  // Field name: style
  {
    size_t item_size = sizeof(ros_message->style);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: aim
  {
    size_t item_size = sizeof(ros_message->aim);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: target
  current_alignment += get_serialized_size_key_geometry_msgs__msg__Point(
    &(ros_message->target), current_alignment);

  // Field name: direction
  {
    size_t item_size = sizeof(ros_message->direction);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: swing_speed
  {
    size_t item_size = sizeof(ros_message->swing_speed);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: release_tilt
  {
    size_t item_size = sizeof(ros_message->release_tilt);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: release_lead
  {
    size_t item_size = sizeof(ros_message->release_lead);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_Goal(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;
  // Field name: ball
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_boccia_interfaces__msg__Ball(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: obstacles
  {
    size_t array_size = 0;
    full_bounded = false;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_boccia_interfaces__msg__Ball(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: style
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: aim
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: target
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_geometry_msgs__msg__Point(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: direction
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: swing_speed
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: release_tilt
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: release_lead
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_Goal;
    is_plain =
      (
      offsetof(DataType, release_lead) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}


static bool _ThrowBall_Goal__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_Goal * ros_message = static_cast<const boccia_interfaces__action__ThrowBall_Goal *>(untyped_ros_message);
  (void)ros_message;
  return cdr_serialize_boccia_interfaces__action__ThrowBall_Goal(ros_message, cdr);
}

static bool _ThrowBall_Goal__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_Goal * ros_message = static_cast<boccia_interfaces__action__ThrowBall_Goal *>(untyped_ros_message);
  (void)ros_message;
  return cdr_deserialize_boccia_interfaces__action__ThrowBall_Goal(cdr, ros_message);
}

static uint32_t _ThrowBall_Goal__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_boccia_interfaces__action__ThrowBall_Goal(
      untyped_ros_message, 0));
}

static size_t _ThrowBall_Goal__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_boccia_interfaces__action__ThrowBall_Goal(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_Goal(
  const boccia_interfaces__action__ThrowBall_Goal * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: ball
  {
    cdr_serialize_with_endpoint_boccia_interfaces__msg__Ball(
      &ros_message->ball, cdr, endpoint_info, serialization_context);
  }

  // Field name: obstacles
  {
    size_t size = ros_message->obstacles.size;
    auto array_ptr = ros_message->obstacles.data;
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_with_endpoint_boccia_interfaces__msg__Ball(
        &array_ptr[i], cdr, endpoint_info, serialization_context);
    }
  }

  // Field name: style
  {
    cdr << ros_message->style;
  }

  // Field name: aim
  {
    cdr << (ros_message->aim ? true : false);
  }

  // Field name: target
  {
    cdr_serialize_with_endpoint_geometry_msgs__msg__Point(
      &ros_message->target, cdr, endpoint_info, serialization_context);
  }

  // Field name: direction
  {
    cdr << ros_message->direction;
  }

  // Field name: swing_speed
  {
    cdr << ros_message->swing_speed;
  }

  // Field name: release_tilt
  {
    cdr << ros_message->release_tilt;
  }

  // Field name: release_lead
  {
    cdr << ros_message->release_lead;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_Goal(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_Goal * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: ball
  {
    cdr_deserialize_with_endpoint_boccia_interfaces__msg__Ball(cdr, &ros_message->ball, endpoint_info, serialization_context);
  }

  // Field name: obstacles
  {
    uint32_t cdrSize;
    cdr >> cdrSize;
    size_t size = static_cast<size_t>(cdrSize);

    // Check there are at least 'size' remaining bytes in the CDR stream before resizing
    auto old_state = cdr.get_state();
    bool correct_size = cdr.jump(size);
    cdr.set_state(old_state);
    if (!correct_size) {
      fprintf(stderr, "sequence size exceeds remaining buffer\n");
      return false;
    }

    if (ros_message->obstacles.data) {
      boccia_interfaces__msg__Ball__Sequence__fini(&ros_message->obstacles);
    }
    if (!boccia_interfaces__msg__Ball__Sequence__init(&ros_message->obstacles, size)) {
      fprintf(stderr, "failed to create array for field 'obstacles'");
      return false;
    }
    auto array_ptr = ros_message->obstacles.data;
    for (size_t i = 0; i < size; ++i) {
      cdr_deserialize_with_endpoint_boccia_interfaces__msg__Ball(cdr, &array_ptr[i], endpoint_info, serialization_context);
    }
  }

  // Field name: style
  {
    cdr >> ros_message->style;
  }

  // Field name: aim
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->aim = tmp ? true : false;
  }

  // Field name: target
  {
    cdr_deserialize_with_endpoint_geometry_msgs__msg__Point(cdr, &ros_message->target, endpoint_info, serialization_context);
  }

  // Field name: direction
  {
    cdr >> ros_message->direction;
  }

  // Field name: swing_speed
  {
    cdr >> ros_message->swing_speed;
  }

  // Field name: release_tilt
  {
    cdr >> ros_message->release_tilt;
  }

  // Field name: release_lead
  {
    cdr >> ros_message->release_lead;
  }

  return true;
}  // NOLINT(readability/fn_size)

static bool _ThrowBall_Goal__cdr_serialize_with_endpoint(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_Goal * ros_message =
    static_cast<const boccia_interfaces__action__ThrowBall_Goal *>(untyped_ros_message);
  return cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_Goal(
    ros_message, cdr, endpoint_info, serialization_context);
}

static bool _ThrowBall_Goal__cdr_deserialize_with_endpoint(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_Goal * ros_message =
    static_cast<boccia_interfaces__action__ThrowBall_Goal *>(untyped_ros_message);
  return cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_Goal(
    cdr, ros_message, endpoint_info, serialization_context);
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool has_buffer_fields_boccia_interfaces__action__ThrowBall_Goal()
{
  return
    has_buffer_fields_boccia_interfaces__msg__Ball() ||
    has_buffer_fields_geometry_msgs__msg__Point();
}

static message_type_support_callbacks_t __callbacks_ThrowBall_Goal = {
  "boccia_interfaces::action",
  "ThrowBall_Goal",
  _ThrowBall_Goal__cdr_serialize,
  _ThrowBall_Goal__cdr_deserialize,
  _ThrowBall_Goal__get_serialized_size,
  _ThrowBall_Goal__max_serialized_size,
  nullptr,
  has_buffer_fields_boccia_interfaces__action__ThrowBall_Goal(),
  _ThrowBall_Goal__cdr_serialize_with_endpoint,
  _ThrowBall_Goal__cdr_deserialize_with_endpoint
};

static rosidl_message_type_support_t _ThrowBall_Goal__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_ThrowBall_Goal,
  get_message_typesupport_handle_function,
  &boccia_interfaces__action__ThrowBall_Goal__get_type_hash,
  &boccia_interfaces__action__ThrowBall_Goal__get_type_description,
  &boccia_interfaces__action__ThrowBall_Goal__get_type_description_sources,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_Goal)() {
  return &_ThrowBall_Goal__type_support;
}

#if defined(__cplusplus)
}
#endif

// already included above
// #include <cassert>
// already included above
// #include <cstddef>
// already included above
// #include <limits>
// already included above
// #include <string>
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "rosidl_typesupport_fastrtps_c/serialization_helpers.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
// already included above
// #include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__struct.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__functions.h"
// already included above
// #include "fastcdr/Cdr.h"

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

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

// already included above
// #include "geometry_msgs/msg/detail/point__functions.h"  // predicted_landing
#include "rosidl_runtime_c/string.h"  // message
#include "rosidl_runtime_c/string_functions.h"  // message

// forward declare type support functions

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_geometry_msgs__msg__Point(
  const geometry_msgs__msg__Point * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_geometry_msgs__msg__Point(
  eprosima::fastcdr::Cdr & cdr,
  geometry_msgs__msg__Point * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_geometry_msgs__msg__Point(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_geometry_msgs__msg__Point(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_key_geometry_msgs__msg__Point(
  const geometry_msgs__msg__Point * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_key_geometry_msgs__msg__Point(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_key_geometry_msgs__msg__Point(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, geometry_msgs, msg, Point)();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_with_endpoint_geometry_msgs__msg__Point(
  const geometry_msgs__msg__Point * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_with_endpoint_geometry_msgs__msg__Point(
  eprosima::fastcdr::Cdr & cdr,
  geometry_msgs__msg__Point * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool has_buffer_fields_geometry_msgs__msg__Point();


using _ThrowBall_Result__ros_msg_type = boccia_interfaces__action__ThrowBall_Result;


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_boccia_interfaces__action__ThrowBall_Result(
  const boccia_interfaces__action__ThrowBall_Result * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: success
  {
    cdr << (ros_message->success ? true : false);
  }

  // Field name: message
  {
    const rosidl_runtime_c__String * str = &ros_message->message;
    if (str->capacity == 0 || str->capacity <= str->size) {
      fprintf(stderr, "string capacity not greater than size\n");
      return false;
    }
    if (str->data[str->size] != '\0') {
      fprintf(stderr, "string not null-terminated\n");
      return false;
    }
    cdr << str->data;
  }

  // Field name: actual_release_tilt
  {
    cdr << ros_message->actual_release_tilt;
  }

  // Field name: predicted_landing
  {
    cdr_serialize_geometry_msgs__msg__Point(
      &ros_message->predicted_landing, cdr);
  }

  // Field name: style
  {
    cdr << ros_message->style;
  }

  // Field name: direction
  {
    cdr << ros_message->direction;
  }

  // Field name: swing_speed
  {
    cdr << ros_message->swing_speed;
  }

  // Field name: release_tilt
  {
    cdr << ros_message->release_tilt;
  }

  // Field name: expected_spread
  {
    cdr << ros_message->expected_spread;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_boccia_interfaces__action__ThrowBall_Result(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_Result * ros_message)
{
  // Field name: success
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->success = tmp ? true : false;
  }

  // Field name: message
  {
    std::string tmp;
    cdr >> tmp;
    if (!ros_message->message.data) {
      rosidl_runtime_c__String__init(&ros_message->message);
    }
    bool succeeded = rosidl_runtime_c__String__assign(
      &ros_message->message,
      tmp.c_str());
    if (!succeeded) {
      fprintf(stderr, "failed to assign string into field 'message'\n");
      return false;
    }
  }

  // Field name: actual_release_tilt
  {
    cdr >> ros_message->actual_release_tilt;
  }

  // Field name: predicted_landing
  {
    cdr_deserialize_geometry_msgs__msg__Point(cdr, &ros_message->predicted_landing);
  }

  // Field name: style
  {
    cdr >> ros_message->style;
  }

  // Field name: direction
  {
    cdr >> ros_message->direction;
  }

  // Field name: swing_speed
  {
    cdr >> ros_message->swing_speed;
  }

  // Field name: release_tilt
  {
    cdr >> ros_message->release_tilt;
  }

  // Field name: expected_spread
  {
    cdr >> ros_message->expected_spread;
  }

  return true;
}  // NOLINT(readability/fn_size)


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_boccia_interfaces__action__ThrowBall_Result(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_Result__ros_msg_type * ros_message = static_cast<const _ThrowBall_Result__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: success
  {
    size_t item_size = sizeof(ros_message->success);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: message
  current_alignment += padding +
    eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
    (ros_message->message.size + 1);

  // Field name: actual_release_tilt
  {
    size_t item_size = sizeof(ros_message->actual_release_tilt);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: predicted_landing
  current_alignment += get_serialized_size_geometry_msgs__msg__Point(
    &(ros_message->predicted_landing), current_alignment);

  // Field name: style
  {
    size_t item_size = sizeof(ros_message->style);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: direction
  {
    size_t item_size = sizeof(ros_message->direction);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: swing_speed
  {
    size_t item_size = sizeof(ros_message->swing_speed);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: release_tilt
  {
    size_t item_size = sizeof(ros_message->release_tilt);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: expected_spread
  {
    size_t item_size = sizeof(ros_message->expected_spread);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_boccia_interfaces__action__ThrowBall_Result(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;

  // Field name: success
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: message
  {
    size_t array_size = 1;
    full_bounded = false;
    is_plain = false;
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += padding +
        eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
        1;
    }
  }

  // Field name: actual_release_tilt
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: predicted_landing
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_geometry_msgs__msg__Point(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: style
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: direction
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: swing_speed
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: release_tilt
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: expected_spread
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }


  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_Result;
    is_plain =
      (
      offsetof(DataType, expected_spread) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_Result(
  const boccia_interfaces__action__ThrowBall_Result * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: success
  {
    cdr << (ros_message->success ? true : false);
  }

  // Field name: message
  {
    const rosidl_runtime_c__String * str = &ros_message->message;
    if (str->capacity == 0 || str->capacity <= str->size) {
      fprintf(stderr, "string capacity not greater than size\n");
      return false;
    }
    if (str->data[str->size] != '\0') {
      fprintf(stderr, "string not null-terminated\n");
      return false;
    }
    cdr << str->data;
  }

  // Field name: actual_release_tilt
  {
    cdr << ros_message->actual_release_tilt;
  }

  // Field name: predicted_landing
  {
    cdr_serialize_key_geometry_msgs__msg__Point(
      &ros_message->predicted_landing, cdr);
  }

  // Field name: style
  {
    cdr << ros_message->style;
  }

  // Field name: direction
  {
    cdr << ros_message->direction;
  }

  // Field name: swing_speed
  {
    cdr << ros_message->swing_speed;
  }

  // Field name: release_tilt
  {
    cdr << ros_message->release_tilt;
  }

  // Field name: expected_spread
  {
    cdr << ros_message->expected_spread;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_Result(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_Result__ros_msg_type * ros_message = static_cast<const _ThrowBall_Result__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;

  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: success
  {
    size_t item_size = sizeof(ros_message->success);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: message
  current_alignment += padding +
    eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
    (ros_message->message.size + 1);

  // Field name: actual_release_tilt
  {
    size_t item_size = sizeof(ros_message->actual_release_tilt);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: predicted_landing
  current_alignment += get_serialized_size_key_geometry_msgs__msg__Point(
    &(ros_message->predicted_landing), current_alignment);

  // Field name: style
  {
    size_t item_size = sizeof(ros_message->style);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: direction
  {
    size_t item_size = sizeof(ros_message->direction);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: swing_speed
  {
    size_t item_size = sizeof(ros_message->swing_speed);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: release_tilt
  {
    size_t item_size = sizeof(ros_message->release_tilt);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: expected_spread
  {
    size_t item_size = sizeof(ros_message->expected_spread);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_Result(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;
  // Field name: success
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: message
  {
    size_t array_size = 1;
    full_bounded = false;
    is_plain = false;
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += padding +
        eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
        1;
    }
  }

  // Field name: actual_release_tilt
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: predicted_landing
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_geometry_msgs__msg__Point(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: style
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: direction
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: swing_speed
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: release_tilt
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Field name: expected_spread
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_Result;
    is_plain =
      (
      offsetof(DataType, expected_spread) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}


static bool _ThrowBall_Result__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_Result * ros_message = static_cast<const boccia_interfaces__action__ThrowBall_Result *>(untyped_ros_message);
  (void)ros_message;
  return cdr_serialize_boccia_interfaces__action__ThrowBall_Result(ros_message, cdr);
}

static bool _ThrowBall_Result__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_Result * ros_message = static_cast<boccia_interfaces__action__ThrowBall_Result *>(untyped_ros_message);
  (void)ros_message;
  return cdr_deserialize_boccia_interfaces__action__ThrowBall_Result(cdr, ros_message);
}

static uint32_t _ThrowBall_Result__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_boccia_interfaces__action__ThrowBall_Result(
      untyped_ros_message, 0));
}

static size_t _ThrowBall_Result__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_boccia_interfaces__action__ThrowBall_Result(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_Result(
  const boccia_interfaces__action__ThrowBall_Result * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: success
  {
    cdr << (ros_message->success ? true : false);
  }

  // Field name: message
  {
    const rosidl_runtime_c__String * str = &ros_message->message;
    if (str->capacity == 0 || str->capacity <= str->size) {
      fprintf(stderr, "string capacity not greater than size\n");
      return false;
    }
    if (str->data[str->size] != '\0') {
      fprintf(stderr, "string not null-terminated\n");
      return false;
    }
    cdr << str->data;
  }

  // Field name: actual_release_tilt
  {
    cdr << ros_message->actual_release_tilt;
  }

  // Field name: predicted_landing
  {
    cdr_serialize_with_endpoint_geometry_msgs__msg__Point(
      &ros_message->predicted_landing, cdr, endpoint_info, serialization_context);
  }

  // Field name: style
  {
    cdr << ros_message->style;
  }

  // Field name: direction
  {
    cdr << ros_message->direction;
  }

  // Field name: swing_speed
  {
    cdr << ros_message->swing_speed;
  }

  // Field name: release_tilt
  {
    cdr << ros_message->release_tilt;
  }

  // Field name: expected_spread
  {
    cdr << ros_message->expected_spread;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_Result(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_Result * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: success
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->success = tmp ? true : false;
  }

  // Field name: message
  {
    std::string tmp;
    cdr >> tmp;
    if (!ros_message->message.data) {
      rosidl_runtime_c__String__init(&ros_message->message);
    }
    bool succeeded = rosidl_runtime_c__String__assign(
      &ros_message->message,
      tmp.c_str());
    if (!succeeded) {
      fprintf(stderr, "failed to assign string into field 'message'\n");
      return false;
    }
  }

  // Field name: actual_release_tilt
  {
    cdr >> ros_message->actual_release_tilt;
  }

  // Field name: predicted_landing
  {
    cdr_deserialize_with_endpoint_geometry_msgs__msg__Point(cdr, &ros_message->predicted_landing, endpoint_info, serialization_context);
  }

  // Field name: style
  {
    cdr >> ros_message->style;
  }

  // Field name: direction
  {
    cdr >> ros_message->direction;
  }

  // Field name: swing_speed
  {
    cdr >> ros_message->swing_speed;
  }

  // Field name: release_tilt
  {
    cdr >> ros_message->release_tilt;
  }

  // Field name: expected_spread
  {
    cdr >> ros_message->expected_spread;
  }

  return true;
}  // NOLINT(readability/fn_size)

static bool _ThrowBall_Result__cdr_serialize_with_endpoint(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_Result * ros_message =
    static_cast<const boccia_interfaces__action__ThrowBall_Result *>(untyped_ros_message);
  return cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_Result(
    ros_message, cdr, endpoint_info, serialization_context);
}

static bool _ThrowBall_Result__cdr_deserialize_with_endpoint(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_Result * ros_message =
    static_cast<boccia_interfaces__action__ThrowBall_Result *>(untyped_ros_message);
  return cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_Result(
    cdr, ros_message, endpoint_info, serialization_context);
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool has_buffer_fields_boccia_interfaces__action__ThrowBall_Result()
{
  return
    has_buffer_fields_geometry_msgs__msg__Point();
}

static message_type_support_callbacks_t __callbacks_ThrowBall_Result = {
  "boccia_interfaces::action",
  "ThrowBall_Result",
  _ThrowBall_Result__cdr_serialize,
  _ThrowBall_Result__cdr_deserialize,
  _ThrowBall_Result__get_serialized_size,
  _ThrowBall_Result__max_serialized_size,
  nullptr,
  has_buffer_fields_boccia_interfaces__action__ThrowBall_Result(),
  _ThrowBall_Result__cdr_serialize_with_endpoint,
  _ThrowBall_Result__cdr_deserialize_with_endpoint
};

static rosidl_message_type_support_t _ThrowBall_Result__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_ThrowBall_Result,
  get_message_typesupport_handle_function,
  &boccia_interfaces__action__ThrowBall_Result__get_type_hash,
  &boccia_interfaces__action__ThrowBall_Result__get_type_description,
  &boccia_interfaces__action__ThrowBall_Result__get_type_description_sources,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_Result)() {
  return &_ThrowBall_Result__type_support;
}

#if defined(__cplusplus)
}
#endif

// already included above
// #include <cassert>
// already included above
// #include <cstddef>
// already included above
// #include <limits>
// already included above
// #include <string>
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "rosidl_typesupport_fastrtps_c/serialization_helpers.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
// already included above
// #include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__struct.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__functions.h"
// already included above
// #include "fastcdr/Cdr.h"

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

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

// already included above
// #include "rosidl_runtime_c/string.h"  // stage
// already included above
// #include "rosidl_runtime_c/string_functions.h"  // stage

// forward declare type support functions


using _ThrowBall_Feedback__ros_msg_type = boccia_interfaces__action__ThrowBall_Feedback;


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_boccia_interfaces__action__ThrowBall_Feedback(
  const boccia_interfaces__action__ThrowBall_Feedback * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: stage
  {
    const rosidl_runtime_c__String * str = &ros_message->stage;
    if (str->capacity == 0 || str->capacity <= str->size) {
      fprintf(stderr, "string capacity not greater than size\n");
      return false;
    }
    if (str->data[str->size] != '\0') {
      fprintf(stderr, "string not null-terminated\n");
      return false;
    }
    cdr << str->data;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_boccia_interfaces__action__ThrowBall_Feedback(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_Feedback * ros_message)
{
  // Field name: stage
  {
    std::string tmp;
    cdr >> tmp;
    if (!ros_message->stage.data) {
      rosidl_runtime_c__String__init(&ros_message->stage);
    }
    bool succeeded = rosidl_runtime_c__String__assign(
      &ros_message->stage,
      tmp.c_str());
    if (!succeeded) {
      fprintf(stderr, "failed to assign string into field 'stage'\n");
      return false;
    }
  }

  return true;
}  // NOLINT(readability/fn_size)


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_boccia_interfaces__action__ThrowBall_Feedback(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_Feedback__ros_msg_type * ros_message = static_cast<const _ThrowBall_Feedback__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: stage
  current_alignment += padding +
    eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
    (ros_message->stage.size + 1);

  return current_alignment - initial_alignment;
}


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_boccia_interfaces__action__ThrowBall_Feedback(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;

  // Field name: stage
  {
    size_t array_size = 1;
    full_bounded = false;
    is_plain = false;
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += padding +
        eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
        1;
    }
  }


  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_Feedback;
    is_plain =
      (
      offsetof(DataType, stage) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_Feedback(
  const boccia_interfaces__action__ThrowBall_Feedback * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: stage
  {
    const rosidl_runtime_c__String * str = &ros_message->stage;
    if (str->capacity == 0 || str->capacity <= str->size) {
      fprintf(stderr, "string capacity not greater than size\n");
      return false;
    }
    if (str->data[str->size] != '\0') {
      fprintf(stderr, "string not null-terminated\n");
      return false;
    }
    cdr << str->data;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_Feedback(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_Feedback__ros_msg_type * ros_message = static_cast<const _ThrowBall_Feedback__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;

  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: stage
  current_alignment += padding +
    eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
    (ros_message->stage.size + 1);

  return current_alignment - initial_alignment;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_Feedback(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;
  // Field name: stage
  {
    size_t array_size = 1;
    full_bounded = false;
    is_plain = false;
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += padding +
        eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
        1;
    }
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_Feedback;
    is_plain =
      (
      offsetof(DataType, stage) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}


static bool _ThrowBall_Feedback__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_Feedback * ros_message = static_cast<const boccia_interfaces__action__ThrowBall_Feedback *>(untyped_ros_message);
  (void)ros_message;
  return cdr_serialize_boccia_interfaces__action__ThrowBall_Feedback(ros_message, cdr);
}

static bool _ThrowBall_Feedback__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_Feedback * ros_message = static_cast<boccia_interfaces__action__ThrowBall_Feedback *>(untyped_ros_message);
  (void)ros_message;
  return cdr_deserialize_boccia_interfaces__action__ThrowBall_Feedback(cdr, ros_message);
}

static uint32_t _ThrowBall_Feedback__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_boccia_interfaces__action__ThrowBall_Feedback(
      untyped_ros_message, 0));
}

static size_t _ThrowBall_Feedback__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_boccia_interfaces__action__ThrowBall_Feedback(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_Feedback(
  const boccia_interfaces__action__ThrowBall_Feedback * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: stage
  {
    const rosidl_runtime_c__String * str = &ros_message->stage;
    if (str->capacity == 0 || str->capacity <= str->size) {
      fprintf(stderr, "string capacity not greater than size\n");
      return false;
    }
    if (str->data[str->size] != '\0') {
      fprintf(stderr, "string not null-terminated\n");
      return false;
    }
    cdr << str->data;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_Feedback(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_Feedback * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: stage
  {
    std::string tmp;
    cdr >> tmp;
    if (!ros_message->stage.data) {
      rosidl_runtime_c__String__init(&ros_message->stage);
    }
    bool succeeded = rosidl_runtime_c__String__assign(
      &ros_message->stage,
      tmp.c_str());
    if (!succeeded) {
      fprintf(stderr, "failed to assign string into field 'stage'\n");
      return false;
    }
  }

  return true;
}  // NOLINT(readability/fn_size)

static bool _ThrowBall_Feedback__cdr_serialize_with_endpoint(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_Feedback * ros_message =
    static_cast<const boccia_interfaces__action__ThrowBall_Feedback *>(untyped_ros_message);
  return cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_Feedback(
    ros_message, cdr, endpoint_info, serialization_context);
}

static bool _ThrowBall_Feedback__cdr_deserialize_with_endpoint(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_Feedback * ros_message =
    static_cast<boccia_interfaces__action__ThrowBall_Feedback *>(untyped_ros_message);
  return cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_Feedback(
    cdr, ros_message, endpoint_info, serialization_context);
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool has_buffer_fields_boccia_interfaces__action__ThrowBall_Feedback()
{
  return
    false;
}

static message_type_support_callbacks_t __callbacks_ThrowBall_Feedback = {
  "boccia_interfaces::action",
  "ThrowBall_Feedback",
  _ThrowBall_Feedback__cdr_serialize,
  _ThrowBall_Feedback__cdr_deserialize,
  _ThrowBall_Feedback__get_serialized_size,
  _ThrowBall_Feedback__max_serialized_size,
  nullptr,
  has_buffer_fields_boccia_interfaces__action__ThrowBall_Feedback(),
  _ThrowBall_Feedback__cdr_serialize_with_endpoint,
  _ThrowBall_Feedback__cdr_deserialize_with_endpoint
};

static rosidl_message_type_support_t _ThrowBall_Feedback__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_ThrowBall_Feedback,
  get_message_typesupport_handle_function,
  &boccia_interfaces__action__ThrowBall_Feedback__get_type_hash,
  &boccia_interfaces__action__ThrowBall_Feedback__get_type_description,
  &boccia_interfaces__action__ThrowBall_Feedback__get_type_description_sources,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_Feedback)() {
  return &_ThrowBall_Feedback__type_support;
}

#if defined(__cplusplus)
}
#endif

// already included above
// #include <cassert>
// already included above
// #include <cstddef>
// already included above
// #include <limits>
// already included above
// #include <string>
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "rosidl_typesupport_fastrtps_c/serialization_helpers.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
// already included above
// #include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__struct.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__functions.h"
// already included above
// #include "fastcdr/Cdr.h"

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

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

// already included above
// #include "boccia_interfaces/action/detail/throw_ball__functions.h"  // goal
#include "unique_identifier_msgs/msg/detail/uuid__functions.h"  // goal_id

// forward declare type support functions

bool cdr_serialize_boccia_interfaces__action__ThrowBall_Goal(
  const boccia_interfaces__action__ThrowBall_Goal * ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool cdr_deserialize_boccia_interfaces__action__ThrowBall_Goal(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_Goal * ros_message);

size_t get_serialized_size_boccia_interfaces__action__ThrowBall_Goal(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_boccia_interfaces__action__ThrowBall_Goal(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_Goal(
  const boccia_interfaces__action__ThrowBall_Goal * ros_message,
  eprosima::fastcdr::Cdr & cdr);

size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_Goal(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_Goal(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_Goal)();

bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_Goal(
  const boccia_interfaces__action__ThrowBall_Goal * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_Goal(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_Goal * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool has_buffer_fields_boccia_interfaces__action__ThrowBall_Goal();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_unique_identifier_msgs__msg__UUID(
  const unique_identifier_msgs__msg__UUID * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_unique_identifier_msgs__msg__UUID(
  eprosima::fastcdr::Cdr & cdr,
  unique_identifier_msgs__msg__UUID * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_unique_identifier_msgs__msg__UUID(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_unique_identifier_msgs__msg__UUID(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_key_unique_identifier_msgs__msg__UUID(
  const unique_identifier_msgs__msg__UUID * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_key_unique_identifier_msgs__msg__UUID(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_key_unique_identifier_msgs__msg__UUID(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, unique_identifier_msgs, msg, UUID)();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_with_endpoint_unique_identifier_msgs__msg__UUID(
  const unique_identifier_msgs__msg__UUID * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_with_endpoint_unique_identifier_msgs__msg__UUID(
  eprosima::fastcdr::Cdr & cdr,
  unique_identifier_msgs__msg__UUID * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool has_buffer_fields_unique_identifier_msgs__msg__UUID();


using _ThrowBall_SendGoal_Request__ros_msg_type = boccia_interfaces__action__ThrowBall_SendGoal_Request;


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  const boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: goal_id
  {
    cdr_serialize_unique_identifier_msgs__msg__UUID(
      &ros_message->goal_id, cdr);
  }

  // Field name: goal
  {
    cdr_serialize_boccia_interfaces__action__ThrowBall_Goal(
      &ros_message->goal, cdr);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message)
{
  // Field name: goal_id
  {
    cdr_deserialize_unique_identifier_msgs__msg__UUID(cdr, &ros_message->goal_id);
  }

  // Field name: goal
  {
    cdr_deserialize_boccia_interfaces__action__ThrowBall_Goal(cdr, &ros_message->goal);
  }

  return true;
}  // NOLINT(readability/fn_size)


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_SendGoal_Request__ros_msg_type * ros_message = static_cast<const _ThrowBall_SendGoal_Request__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: goal_id
  current_alignment += get_serialized_size_unique_identifier_msgs__msg__UUID(
    &(ros_message->goal_id), current_alignment);

  // Field name: goal
  current_alignment += get_serialized_size_boccia_interfaces__action__ThrowBall_Goal(
    &(ros_message->goal), current_alignment);

  return current_alignment - initial_alignment;
}


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;

  // Field name: goal_id
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_unique_identifier_msgs__msg__UUID(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: goal
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_boccia_interfaces__action__ThrowBall_Goal(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }


  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_SendGoal_Request;
    is_plain =
      (
      offsetof(DataType, goal) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  const boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: goal_id
  {
    cdr_serialize_key_unique_identifier_msgs__msg__UUID(
      &ros_message->goal_id, cdr);
  }

  // Field name: goal
  {
    cdr_serialize_key_boccia_interfaces__action__ThrowBall_Goal(
      &ros_message->goal, cdr);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_SendGoal_Request__ros_msg_type * ros_message = static_cast<const _ThrowBall_SendGoal_Request__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;

  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: goal_id
  current_alignment += get_serialized_size_key_unique_identifier_msgs__msg__UUID(
    &(ros_message->goal_id), current_alignment);

  // Field name: goal
  current_alignment += get_serialized_size_key_boccia_interfaces__action__ThrowBall_Goal(
    &(ros_message->goal), current_alignment);

  return current_alignment - initial_alignment;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;
  // Field name: goal_id
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_unique_identifier_msgs__msg__UUID(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: goal
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_boccia_interfaces__action__ThrowBall_Goal(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_SendGoal_Request;
    is_plain =
      (
      offsetof(DataType, goal) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}


static bool _ThrowBall_SendGoal_Request__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message = static_cast<const boccia_interfaces__action__ThrowBall_SendGoal_Request *>(untyped_ros_message);
  (void)ros_message;
  return cdr_serialize_boccia_interfaces__action__ThrowBall_SendGoal_Request(ros_message, cdr);
}

static bool _ThrowBall_SendGoal_Request__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message = static_cast<boccia_interfaces__action__ThrowBall_SendGoal_Request *>(untyped_ros_message);
  (void)ros_message;
  return cdr_deserialize_boccia_interfaces__action__ThrowBall_SendGoal_Request(cdr, ros_message);
}

static uint32_t _ThrowBall_SendGoal_Request__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Request(
      untyped_ros_message, 0));
}

static size_t _ThrowBall_SendGoal_Request__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Request(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  const boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: goal_id
  {
    cdr_serialize_with_endpoint_unique_identifier_msgs__msg__UUID(
      &ros_message->goal_id, cdr, endpoint_info, serialization_context);
  }

  // Field name: goal
  {
    cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_Goal(
      &ros_message->goal, cdr, endpoint_info, serialization_context);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: goal_id
  {
    cdr_deserialize_with_endpoint_unique_identifier_msgs__msg__UUID(cdr, &ros_message->goal_id, endpoint_info, serialization_context);
  }

  // Field name: goal
  {
    cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_Goal(cdr, &ros_message->goal, endpoint_info, serialization_context);
  }

  return true;
}  // NOLINT(readability/fn_size)

static bool _ThrowBall_SendGoal_Request__cdr_serialize_with_endpoint(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message =
    static_cast<const boccia_interfaces__action__ThrowBall_SendGoal_Request *>(untyped_ros_message);
  return cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Request(
    ros_message, cdr, endpoint_info, serialization_context);
}

static bool _ThrowBall_SendGoal_Request__cdr_deserialize_with_endpoint(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message =
    static_cast<boccia_interfaces__action__ThrowBall_SendGoal_Request *>(untyped_ros_message);
  return cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Request(
    cdr, ros_message, endpoint_info, serialization_context);
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool has_buffer_fields_boccia_interfaces__action__ThrowBall_SendGoal_Request()
{
  return
    has_buffer_fields_unique_identifier_msgs__msg__UUID() ||
    has_buffer_fields_boccia_interfaces__action__ThrowBall_Goal();
}

static message_type_support_callbacks_t __callbacks_ThrowBall_SendGoal_Request = {
  "boccia_interfaces::action",
  "ThrowBall_SendGoal_Request",
  _ThrowBall_SendGoal_Request__cdr_serialize,
  _ThrowBall_SendGoal_Request__cdr_deserialize,
  _ThrowBall_SendGoal_Request__get_serialized_size,
  _ThrowBall_SendGoal_Request__max_serialized_size,
  nullptr,
  has_buffer_fields_boccia_interfaces__action__ThrowBall_SendGoal_Request(),
  _ThrowBall_SendGoal_Request__cdr_serialize_with_endpoint,
  _ThrowBall_SendGoal_Request__cdr_deserialize_with_endpoint
};

static rosidl_message_type_support_t _ThrowBall_SendGoal_Request__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_ThrowBall_SendGoal_Request,
  get_message_typesupport_handle_function,
  &boccia_interfaces__action__ThrowBall_SendGoal_Request__get_type_hash,
  &boccia_interfaces__action__ThrowBall_SendGoal_Request__get_type_description,
  &boccia_interfaces__action__ThrowBall_SendGoal_Request__get_type_description_sources,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_SendGoal_Request)() {
  return &_ThrowBall_SendGoal_Request__type_support;
}

#if defined(__cplusplus)
}
#endif

// already included above
// #include <cassert>
// already included above
// #include <cstddef>
// already included above
// #include <limits>
// already included above
// #include <string>
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "rosidl_typesupport_fastrtps_c/serialization_helpers.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
// already included above
// #include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__struct.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__functions.h"
// already included above
// #include "fastcdr/Cdr.h"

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

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

#include "builtin_interfaces/msg/detail/time__functions.h"  // stamp

// forward declare type support functions

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_builtin_interfaces__msg__Time(
  const builtin_interfaces__msg__Time * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_builtin_interfaces__msg__Time(
  eprosima::fastcdr::Cdr & cdr,
  builtin_interfaces__msg__Time * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_builtin_interfaces__msg__Time(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_builtin_interfaces__msg__Time(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_key_builtin_interfaces__msg__Time(
  const builtin_interfaces__msg__Time * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_key_builtin_interfaces__msg__Time(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_key_builtin_interfaces__msg__Time(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, builtin_interfaces, msg, Time)();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_with_endpoint_builtin_interfaces__msg__Time(
  const builtin_interfaces__msg__Time * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_with_endpoint_builtin_interfaces__msg__Time(
  eprosima::fastcdr::Cdr & cdr,
  builtin_interfaces__msg__Time * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool has_buffer_fields_builtin_interfaces__msg__Time();


using _ThrowBall_SendGoal_Response__ros_msg_type = boccia_interfaces__action__ThrowBall_SendGoal_Response;


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  const boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: accepted
  {
    cdr << (ros_message->accepted ? true : false);
  }

  // Field name: stamp
  {
    cdr_serialize_builtin_interfaces__msg__Time(
      &ros_message->stamp, cdr);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message)
{
  // Field name: accepted
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->accepted = tmp ? true : false;
  }

  // Field name: stamp
  {
    cdr_deserialize_builtin_interfaces__msg__Time(cdr, &ros_message->stamp);
  }

  return true;
}  // NOLINT(readability/fn_size)


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_SendGoal_Response__ros_msg_type * ros_message = static_cast<const _ThrowBall_SendGoal_Response__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: accepted
  {
    size_t item_size = sizeof(ros_message->accepted);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: stamp
  current_alignment += get_serialized_size_builtin_interfaces__msg__Time(
    &(ros_message->stamp), current_alignment);

  return current_alignment - initial_alignment;
}


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;

  // Field name: accepted
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: stamp
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_builtin_interfaces__msg__Time(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }


  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_SendGoal_Response;
    is_plain =
      (
      offsetof(DataType, stamp) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  const boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: accepted
  {
    cdr << (ros_message->accepted ? true : false);
  }

  // Field name: stamp
  {
    cdr_serialize_key_builtin_interfaces__msg__Time(
      &ros_message->stamp, cdr);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_SendGoal_Response__ros_msg_type * ros_message = static_cast<const _ThrowBall_SendGoal_Response__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;

  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: accepted
  {
    size_t item_size = sizeof(ros_message->accepted);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: stamp
  current_alignment += get_serialized_size_key_builtin_interfaces__msg__Time(
    &(ros_message->stamp), current_alignment);

  return current_alignment - initial_alignment;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;
  // Field name: accepted
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: stamp
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_builtin_interfaces__msg__Time(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_SendGoal_Response;
    is_plain =
      (
      offsetof(DataType, stamp) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}


static bool _ThrowBall_SendGoal_Response__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message = static_cast<const boccia_interfaces__action__ThrowBall_SendGoal_Response *>(untyped_ros_message);
  (void)ros_message;
  return cdr_serialize_boccia_interfaces__action__ThrowBall_SendGoal_Response(ros_message, cdr);
}

static bool _ThrowBall_SendGoal_Response__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message = static_cast<boccia_interfaces__action__ThrowBall_SendGoal_Response *>(untyped_ros_message);
  (void)ros_message;
  return cdr_deserialize_boccia_interfaces__action__ThrowBall_SendGoal_Response(cdr, ros_message);
}

static uint32_t _ThrowBall_SendGoal_Response__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Response(
      untyped_ros_message, 0));
}

static size_t _ThrowBall_SendGoal_Response__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Response(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  const boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: accepted
  {
    cdr << (ros_message->accepted ? true : false);
  }

  // Field name: stamp
  {
    cdr_serialize_with_endpoint_builtin_interfaces__msg__Time(
      &ros_message->stamp, cdr, endpoint_info, serialization_context);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: accepted
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->accepted = tmp ? true : false;
  }

  // Field name: stamp
  {
    cdr_deserialize_with_endpoint_builtin_interfaces__msg__Time(cdr, &ros_message->stamp, endpoint_info, serialization_context);
  }

  return true;
}  // NOLINT(readability/fn_size)

static bool _ThrowBall_SendGoal_Response__cdr_serialize_with_endpoint(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message =
    static_cast<const boccia_interfaces__action__ThrowBall_SendGoal_Response *>(untyped_ros_message);
  return cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Response(
    ros_message, cdr, endpoint_info, serialization_context);
}

static bool _ThrowBall_SendGoal_Response__cdr_deserialize_with_endpoint(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message =
    static_cast<boccia_interfaces__action__ThrowBall_SendGoal_Response *>(untyped_ros_message);
  return cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Response(
    cdr, ros_message, endpoint_info, serialization_context);
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool has_buffer_fields_boccia_interfaces__action__ThrowBall_SendGoal_Response()
{
  return
    has_buffer_fields_builtin_interfaces__msg__Time();
}

static message_type_support_callbacks_t __callbacks_ThrowBall_SendGoal_Response = {
  "boccia_interfaces::action",
  "ThrowBall_SendGoal_Response",
  _ThrowBall_SendGoal_Response__cdr_serialize,
  _ThrowBall_SendGoal_Response__cdr_deserialize,
  _ThrowBall_SendGoal_Response__get_serialized_size,
  _ThrowBall_SendGoal_Response__max_serialized_size,
  nullptr,
  has_buffer_fields_boccia_interfaces__action__ThrowBall_SendGoal_Response(),
  _ThrowBall_SendGoal_Response__cdr_serialize_with_endpoint,
  _ThrowBall_SendGoal_Response__cdr_deserialize_with_endpoint
};

static rosidl_message_type_support_t _ThrowBall_SendGoal_Response__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_ThrowBall_SendGoal_Response,
  get_message_typesupport_handle_function,
  &boccia_interfaces__action__ThrowBall_SendGoal_Response__get_type_hash,
  &boccia_interfaces__action__ThrowBall_SendGoal_Response__get_type_description,
  &boccia_interfaces__action__ThrowBall_SendGoal_Response__get_type_description_sources,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_SendGoal_Response)() {
  return &_ThrowBall_SendGoal_Response__type_support;
}

#if defined(__cplusplus)
}
#endif

// already included above
// #include <cassert>
// already included above
// #include <cstddef>
// already included above
// #include <limits>
// already included above
// #include <string>
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "rosidl_typesupport_fastrtps_c/serialization_helpers.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
// already included above
// #include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__struct.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__functions.h"
// already included above
// #include "fastcdr/Cdr.h"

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

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

#include "service_msgs/msg/detail/service_event_info__functions.h"  // info

// forward declare type support functions

bool cdr_serialize_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  const boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool cdr_deserialize_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message);

size_t get_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  const boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message,
  eprosima::fastcdr::Cdr & cdr);

size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_SendGoal_Request)();

bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  const boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Request(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_SendGoal_Request * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool has_buffer_fields_boccia_interfaces__action__ThrowBall_SendGoal_Request();

bool cdr_serialize_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  const boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool cdr_deserialize_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message);

size_t get_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  const boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message,
  eprosima::fastcdr::Cdr & cdr);

size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_SendGoal_Response)();

bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  const boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Response(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_SendGoal_Response * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool has_buffer_fields_boccia_interfaces__action__ThrowBall_SendGoal_Response();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_service_msgs__msg__ServiceEventInfo(
  const service_msgs__msg__ServiceEventInfo * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_service_msgs__msg__ServiceEventInfo(
  eprosima::fastcdr::Cdr & cdr,
  service_msgs__msg__ServiceEventInfo * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_service_msgs__msg__ServiceEventInfo(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_service_msgs__msg__ServiceEventInfo(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_key_service_msgs__msg__ServiceEventInfo(
  const service_msgs__msg__ServiceEventInfo * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_key_service_msgs__msg__ServiceEventInfo(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_key_service_msgs__msg__ServiceEventInfo(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, service_msgs, msg, ServiceEventInfo)();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_with_endpoint_service_msgs__msg__ServiceEventInfo(
  const service_msgs__msg__ServiceEventInfo * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_with_endpoint_service_msgs__msg__ServiceEventInfo(
  eprosima::fastcdr::Cdr & cdr,
  service_msgs__msg__ServiceEventInfo * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool has_buffer_fields_service_msgs__msg__ServiceEventInfo();


using _ThrowBall_SendGoal_Event__ros_msg_type = boccia_interfaces__action__ThrowBall_SendGoal_Event;


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_boccia_interfaces__action__ThrowBall_SendGoal_Event(
  const boccia_interfaces__action__ThrowBall_SendGoal_Event * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: info
  {
    cdr_serialize_service_msgs__msg__ServiceEventInfo(
      &ros_message->info, cdr);
  }

  // Field name: request
  {
    size_t size = ros_message->request.size;
    auto array_ptr = ros_message->request.data;
    if (size > 1) {
      fprintf(stderr, "array size exceeds upper bound\n");
      return false;
    }
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_boccia_interfaces__action__ThrowBall_SendGoal_Request(
        &array_ptr[i], cdr);
    }
  }

  // Field name: response
  {
    size_t size = ros_message->response.size;
    auto array_ptr = ros_message->response.data;
    if (size > 1) {
      fprintf(stderr, "array size exceeds upper bound\n");
      return false;
    }
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_boccia_interfaces__action__ThrowBall_SendGoal_Response(
        &array_ptr[i], cdr);
    }
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_boccia_interfaces__action__ThrowBall_SendGoal_Event(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_SendGoal_Event * ros_message)
{
  // Field name: info
  {
    cdr_deserialize_service_msgs__msg__ServiceEventInfo(cdr, &ros_message->info);
  }

  // Field name: request
  {
    uint32_t cdrSize;
    cdr >> cdrSize;
    size_t size = static_cast<size_t>(cdrSize);

    // Check there are at least 'size' remaining bytes in the CDR stream before resizing
    auto old_state = cdr.get_state();
    bool correct_size = cdr.jump(size);
    cdr.set_state(old_state);
    if (!correct_size) {
      fprintf(stderr, "sequence size exceeds remaining buffer\n");
      return false;
    }

    if (ros_message->request.data) {
      boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence__fini(&ros_message->request);
    }
    if (!boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence__init(&ros_message->request, size)) {
      fprintf(stderr, "failed to create array for field 'request'");
      return false;
    }
    auto array_ptr = ros_message->request.data;
    for (size_t i = 0; i < size; ++i) {
      cdr_deserialize_boccia_interfaces__action__ThrowBall_SendGoal_Request(cdr, &array_ptr[i]);
    }
  }

  // Field name: response
  {
    uint32_t cdrSize;
    cdr >> cdrSize;
    size_t size = static_cast<size_t>(cdrSize);

    // Check there are at least 'size' remaining bytes in the CDR stream before resizing
    auto old_state = cdr.get_state();
    bool correct_size = cdr.jump(size);
    cdr.set_state(old_state);
    if (!correct_size) {
      fprintf(stderr, "sequence size exceeds remaining buffer\n");
      return false;
    }

    if (ros_message->response.data) {
      boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence__fini(&ros_message->response);
    }
    if (!boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence__init(&ros_message->response, size)) {
      fprintf(stderr, "failed to create array for field 'response'");
      return false;
    }
    auto array_ptr = ros_message->response.data;
    for (size_t i = 0; i < size; ++i) {
      cdr_deserialize_boccia_interfaces__action__ThrowBall_SendGoal_Response(cdr, &array_ptr[i]);
    }
  }

  return true;
}  // NOLINT(readability/fn_size)


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Event(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_SendGoal_Event__ros_msg_type * ros_message = static_cast<const _ThrowBall_SendGoal_Event__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: info
  current_alignment += get_serialized_size_service_msgs__msg__ServiceEventInfo(
    &(ros_message->info), current_alignment);

  // Field name: request
  {
    size_t array_size = ros_message->request.size;
    auto array_ptr = ros_message->request.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Request(
        &array_ptr[index], current_alignment);
    }
  }

  // Field name: response
  {
    size_t array_size = ros_message->response.size;
    auto array_ptr = ros_message->response.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Response(
        &array_ptr[index], current_alignment);
    }
  }

  return current_alignment - initial_alignment;
}


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Event(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;

  // Field name: info
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_service_msgs__msg__ServiceEventInfo(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: request
  {
    size_t array_size = 1;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Request(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: response
  {
    size_t array_size = 1;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Response(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }


  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_SendGoal_Event;
    is_plain =
      (
      offsetof(DataType, response) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_SendGoal_Event(
  const boccia_interfaces__action__ThrowBall_SendGoal_Event * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: info
  {
    cdr_serialize_key_service_msgs__msg__ServiceEventInfo(
      &ros_message->info, cdr);
  }

  // Field name: request
  {
    size_t size = ros_message->request.size;
    auto array_ptr = ros_message->request.data;
    if (size > 1) {
      fprintf(stderr, "array size exceeds upper bound\n");
      return false;
    }
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_key_boccia_interfaces__action__ThrowBall_SendGoal_Request(
        &array_ptr[i], cdr);
    }
  }

  // Field name: response
  {
    size_t size = ros_message->response.size;
    auto array_ptr = ros_message->response.data;
    if (size > 1) {
      fprintf(stderr, "array size exceeds upper bound\n");
      return false;
    }
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_key_boccia_interfaces__action__ThrowBall_SendGoal_Response(
        &array_ptr[i], cdr);
    }
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Event(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_SendGoal_Event__ros_msg_type * ros_message = static_cast<const _ThrowBall_SendGoal_Event__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;

  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: info
  current_alignment += get_serialized_size_key_service_msgs__msg__ServiceEventInfo(
    &(ros_message->info), current_alignment);

  // Field name: request
  {
    size_t array_size = ros_message->request.size;
    auto array_ptr = ros_message->request.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Request(
        &array_ptr[index], current_alignment);
    }
  }

  // Field name: response
  {
    size_t array_size = ros_message->response.size;
    auto array_ptr = ros_message->response.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Response(
        &array_ptr[index], current_alignment);
    }
  }

  return current_alignment - initial_alignment;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Event(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;
  // Field name: info
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_service_msgs__msg__ServiceEventInfo(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: request
  {
    size_t array_size = 1;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Request(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: response
  {
    size_t array_size = 1;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_boccia_interfaces__action__ThrowBall_SendGoal_Response(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_SendGoal_Event;
    is_plain =
      (
      offsetof(DataType, response) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}


static bool _ThrowBall_SendGoal_Event__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_SendGoal_Event * ros_message = static_cast<const boccia_interfaces__action__ThrowBall_SendGoal_Event *>(untyped_ros_message);
  (void)ros_message;
  return cdr_serialize_boccia_interfaces__action__ThrowBall_SendGoal_Event(ros_message, cdr);
}

static bool _ThrowBall_SendGoal_Event__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_SendGoal_Event * ros_message = static_cast<boccia_interfaces__action__ThrowBall_SendGoal_Event *>(untyped_ros_message);
  (void)ros_message;
  return cdr_deserialize_boccia_interfaces__action__ThrowBall_SendGoal_Event(cdr, ros_message);
}

static uint32_t _ThrowBall_SendGoal_Event__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Event(
      untyped_ros_message, 0));
}

static size_t _ThrowBall_SendGoal_Event__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_boccia_interfaces__action__ThrowBall_SendGoal_Event(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Event(
  const boccia_interfaces__action__ThrowBall_SendGoal_Event * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: info
  {
    cdr_serialize_with_endpoint_service_msgs__msg__ServiceEventInfo(
      &ros_message->info, cdr, endpoint_info, serialization_context);
  }

  // Field name: request
  {
    size_t size = ros_message->request.size;
    auto array_ptr = ros_message->request.data;
    if (size > 1) {
      fprintf(stderr, "array size exceeds upper bound\n");
      return false;
    }
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Request(
        &array_ptr[i], cdr, endpoint_info, serialization_context);
    }
  }

  // Field name: response
  {
    size_t size = ros_message->response.size;
    auto array_ptr = ros_message->response.data;
    if (size > 1) {
      fprintf(stderr, "array size exceeds upper bound\n");
      return false;
    }
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Response(
        &array_ptr[i], cdr, endpoint_info, serialization_context);
    }
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Event(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_SendGoal_Event * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: info
  {
    cdr_deserialize_with_endpoint_service_msgs__msg__ServiceEventInfo(cdr, &ros_message->info, endpoint_info, serialization_context);
  }

  // Field name: request
  {
    uint32_t cdrSize;
    cdr >> cdrSize;
    size_t size = static_cast<size_t>(cdrSize);

    // Check there are at least 'size' remaining bytes in the CDR stream before resizing
    auto old_state = cdr.get_state();
    bool correct_size = cdr.jump(size);
    cdr.set_state(old_state);
    if (!correct_size) {
      fprintf(stderr, "sequence size exceeds remaining buffer\n");
      return false;
    }

    if (ros_message->request.data) {
      boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence__fini(&ros_message->request);
    }
    if (!boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence__init(&ros_message->request, size)) {
      fprintf(stderr, "failed to create array for field 'request'");
      return false;
    }
    auto array_ptr = ros_message->request.data;
    for (size_t i = 0; i < size; ++i) {
      cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Request(cdr, &array_ptr[i], endpoint_info, serialization_context);
    }
  }

  // Field name: response
  {
    uint32_t cdrSize;
    cdr >> cdrSize;
    size_t size = static_cast<size_t>(cdrSize);

    // Check there are at least 'size' remaining bytes in the CDR stream before resizing
    auto old_state = cdr.get_state();
    bool correct_size = cdr.jump(size);
    cdr.set_state(old_state);
    if (!correct_size) {
      fprintf(stderr, "sequence size exceeds remaining buffer\n");
      return false;
    }

    if (ros_message->response.data) {
      boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence__fini(&ros_message->response);
    }
    if (!boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence__init(&ros_message->response, size)) {
      fprintf(stderr, "failed to create array for field 'response'");
      return false;
    }
    auto array_ptr = ros_message->response.data;
    for (size_t i = 0; i < size; ++i) {
      cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Response(cdr, &array_ptr[i], endpoint_info, serialization_context);
    }
  }

  return true;
}  // NOLINT(readability/fn_size)

static bool _ThrowBall_SendGoal_Event__cdr_serialize_with_endpoint(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_SendGoal_Event * ros_message =
    static_cast<const boccia_interfaces__action__ThrowBall_SendGoal_Event *>(untyped_ros_message);
  return cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Event(
    ros_message, cdr, endpoint_info, serialization_context);
}

static bool _ThrowBall_SendGoal_Event__cdr_deserialize_with_endpoint(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_SendGoal_Event * ros_message =
    static_cast<boccia_interfaces__action__ThrowBall_SendGoal_Event *>(untyped_ros_message);
  return cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_SendGoal_Event(
    cdr, ros_message, endpoint_info, serialization_context);
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool has_buffer_fields_boccia_interfaces__action__ThrowBall_SendGoal_Event()
{
  return
    has_buffer_fields_service_msgs__msg__ServiceEventInfo() ||
    has_buffer_fields_boccia_interfaces__action__ThrowBall_SendGoal_Request() ||
    has_buffer_fields_boccia_interfaces__action__ThrowBall_SendGoal_Response();
}

static message_type_support_callbacks_t __callbacks_ThrowBall_SendGoal_Event = {
  "boccia_interfaces::action",
  "ThrowBall_SendGoal_Event",
  _ThrowBall_SendGoal_Event__cdr_serialize,
  _ThrowBall_SendGoal_Event__cdr_deserialize,
  _ThrowBall_SendGoal_Event__get_serialized_size,
  _ThrowBall_SendGoal_Event__max_serialized_size,
  nullptr,
  has_buffer_fields_boccia_interfaces__action__ThrowBall_SendGoal_Event(),
  _ThrowBall_SendGoal_Event__cdr_serialize_with_endpoint,
  _ThrowBall_SendGoal_Event__cdr_deserialize_with_endpoint
};

static rosidl_message_type_support_t _ThrowBall_SendGoal_Event__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_ThrowBall_SendGoal_Event,
  get_message_typesupport_handle_function,
  &boccia_interfaces__action__ThrowBall_SendGoal_Event__get_type_hash,
  &boccia_interfaces__action__ThrowBall_SendGoal_Event__get_type_description,
  &boccia_interfaces__action__ThrowBall_SendGoal_Event__get_type_description_sources,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_SendGoal_Event)() {
  return &_ThrowBall_SendGoal_Event__type_support;
}

#if defined(__cplusplus)
}
#endif

#include "rosidl_typesupport_fastrtps_cpp/service_type_support.h"
#include "rosidl_typesupport_cpp/service_type_support.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "boccia_interfaces/action/throw_ball.h"

#if defined(__cplusplus)
extern "C"
{
#endif

static service_type_support_callbacks_t ThrowBall_SendGoal__callbacks = {
  "boccia_interfaces::action",
  "ThrowBall_SendGoal",
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_SendGoal_Request)(),
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_SendGoal_Response)(),
};

static rosidl_service_type_support_t ThrowBall_SendGoal__handle = {
  rosidl_typesupport_fastrtps_c__identifier,
  &ThrowBall_SendGoal__callbacks,
  get_service_typesupport_handle_function,
  &_ThrowBall_SendGoal_Request__type_support,
  &_ThrowBall_SendGoal_Response__type_support,
  &_ThrowBall_SendGoal_Event__type_support,
  ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_CREATE_EVENT_MESSAGE_SYMBOL_NAME(
    rosidl_typesupport_c,
    boccia_interfaces,
    action,
    ThrowBall_SendGoal
  ),
  ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_DESTROY_EVENT_MESSAGE_SYMBOL_NAME(
    rosidl_typesupport_c,
    boccia_interfaces,
    action,
    ThrowBall_SendGoal
  ),
  &boccia_interfaces__action__ThrowBall_SendGoal__get_type_hash,
  &boccia_interfaces__action__ThrowBall_SendGoal__get_type_description,
  &boccia_interfaces__action__ThrowBall_SendGoal__get_type_description_sources,
};

const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_SendGoal)() {
  return &ThrowBall_SendGoal__handle;
}

#if defined(__cplusplus)
}
#endif

// already included above
// #include <cassert>
// already included above
// #include <cstddef>
// already included above
// #include <limits>
// already included above
// #include <string>
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "rosidl_typesupport_fastrtps_c/serialization_helpers.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
// already included above
// #include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__struct.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__functions.h"
// already included above
// #include "fastcdr/Cdr.h"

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

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__functions.h"  // goal_id

// forward declare type support functions

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_unique_identifier_msgs__msg__UUID(
  const unique_identifier_msgs__msg__UUID * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_unique_identifier_msgs__msg__UUID(
  eprosima::fastcdr::Cdr & cdr,
  unique_identifier_msgs__msg__UUID * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_unique_identifier_msgs__msg__UUID(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_unique_identifier_msgs__msg__UUID(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_key_unique_identifier_msgs__msg__UUID(
  const unique_identifier_msgs__msg__UUID * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_key_unique_identifier_msgs__msg__UUID(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_key_unique_identifier_msgs__msg__UUID(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, unique_identifier_msgs, msg, UUID)();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_with_endpoint_unique_identifier_msgs__msg__UUID(
  const unique_identifier_msgs__msg__UUID * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_with_endpoint_unique_identifier_msgs__msg__UUID(
  eprosima::fastcdr::Cdr & cdr,
  unique_identifier_msgs__msg__UUID * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool has_buffer_fields_unique_identifier_msgs__msg__UUID();


using _ThrowBall_GetResult_Request__ros_msg_type = boccia_interfaces__action__ThrowBall_GetResult_Request;


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_boccia_interfaces__action__ThrowBall_GetResult_Request(
  const boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: goal_id
  {
    cdr_serialize_unique_identifier_msgs__msg__UUID(
      &ros_message->goal_id, cdr);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_boccia_interfaces__action__ThrowBall_GetResult_Request(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message)
{
  // Field name: goal_id
  {
    cdr_deserialize_unique_identifier_msgs__msg__UUID(cdr, &ros_message->goal_id);
  }

  return true;
}  // NOLINT(readability/fn_size)


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Request(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_GetResult_Request__ros_msg_type * ros_message = static_cast<const _ThrowBall_GetResult_Request__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: goal_id
  current_alignment += get_serialized_size_unique_identifier_msgs__msg__UUID(
    &(ros_message->goal_id), current_alignment);

  return current_alignment - initial_alignment;
}


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Request(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;

  // Field name: goal_id
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_unique_identifier_msgs__msg__UUID(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }


  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_GetResult_Request;
    is_plain =
      (
      offsetof(DataType, goal_id) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_GetResult_Request(
  const boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: goal_id
  {
    cdr_serialize_key_unique_identifier_msgs__msg__UUID(
      &ros_message->goal_id, cdr);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Request(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_GetResult_Request__ros_msg_type * ros_message = static_cast<const _ThrowBall_GetResult_Request__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;

  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: goal_id
  current_alignment += get_serialized_size_key_unique_identifier_msgs__msg__UUID(
    &(ros_message->goal_id), current_alignment);

  return current_alignment - initial_alignment;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Request(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;
  // Field name: goal_id
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_unique_identifier_msgs__msg__UUID(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_GetResult_Request;
    is_plain =
      (
      offsetof(DataType, goal_id) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}


static bool _ThrowBall_GetResult_Request__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message = static_cast<const boccia_interfaces__action__ThrowBall_GetResult_Request *>(untyped_ros_message);
  (void)ros_message;
  return cdr_serialize_boccia_interfaces__action__ThrowBall_GetResult_Request(ros_message, cdr);
}

static bool _ThrowBall_GetResult_Request__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message = static_cast<boccia_interfaces__action__ThrowBall_GetResult_Request *>(untyped_ros_message);
  (void)ros_message;
  return cdr_deserialize_boccia_interfaces__action__ThrowBall_GetResult_Request(cdr, ros_message);
}

static uint32_t _ThrowBall_GetResult_Request__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Request(
      untyped_ros_message, 0));
}

static size_t _ThrowBall_GetResult_Request__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Request(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Request(
  const boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: goal_id
  {
    cdr_serialize_with_endpoint_unique_identifier_msgs__msg__UUID(
      &ros_message->goal_id, cdr, endpoint_info, serialization_context);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Request(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: goal_id
  {
    cdr_deserialize_with_endpoint_unique_identifier_msgs__msg__UUID(cdr, &ros_message->goal_id, endpoint_info, serialization_context);
  }

  return true;
}  // NOLINT(readability/fn_size)

static bool _ThrowBall_GetResult_Request__cdr_serialize_with_endpoint(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message =
    static_cast<const boccia_interfaces__action__ThrowBall_GetResult_Request *>(untyped_ros_message);
  return cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Request(
    ros_message, cdr, endpoint_info, serialization_context);
}

static bool _ThrowBall_GetResult_Request__cdr_deserialize_with_endpoint(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message =
    static_cast<boccia_interfaces__action__ThrowBall_GetResult_Request *>(untyped_ros_message);
  return cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Request(
    cdr, ros_message, endpoint_info, serialization_context);
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool has_buffer_fields_boccia_interfaces__action__ThrowBall_GetResult_Request()
{
  return
    has_buffer_fields_unique_identifier_msgs__msg__UUID();
}

static message_type_support_callbacks_t __callbacks_ThrowBall_GetResult_Request = {
  "boccia_interfaces::action",
  "ThrowBall_GetResult_Request",
  _ThrowBall_GetResult_Request__cdr_serialize,
  _ThrowBall_GetResult_Request__cdr_deserialize,
  _ThrowBall_GetResult_Request__get_serialized_size,
  _ThrowBall_GetResult_Request__max_serialized_size,
  nullptr,
  has_buffer_fields_boccia_interfaces__action__ThrowBall_GetResult_Request(),
  _ThrowBall_GetResult_Request__cdr_serialize_with_endpoint,
  _ThrowBall_GetResult_Request__cdr_deserialize_with_endpoint
};

static rosidl_message_type_support_t _ThrowBall_GetResult_Request__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_ThrowBall_GetResult_Request,
  get_message_typesupport_handle_function,
  &boccia_interfaces__action__ThrowBall_GetResult_Request__get_type_hash,
  &boccia_interfaces__action__ThrowBall_GetResult_Request__get_type_description,
  &boccia_interfaces__action__ThrowBall_GetResult_Request__get_type_description_sources,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_GetResult_Request)() {
  return &_ThrowBall_GetResult_Request__type_support;
}

#if defined(__cplusplus)
}
#endif

// already included above
// #include <cassert>
// already included above
// #include <cstddef>
// already included above
// #include <limits>
// already included above
// #include <string>
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "rosidl_typesupport_fastrtps_c/serialization_helpers.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
// already included above
// #include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__struct.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__functions.h"
// already included above
// #include "fastcdr/Cdr.h"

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

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

// already included above
// #include "boccia_interfaces/action/detail/throw_ball__functions.h"  // result

// forward declare type support functions

bool cdr_serialize_boccia_interfaces__action__ThrowBall_Result(
  const boccia_interfaces__action__ThrowBall_Result * ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool cdr_deserialize_boccia_interfaces__action__ThrowBall_Result(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_Result * ros_message);

size_t get_serialized_size_boccia_interfaces__action__ThrowBall_Result(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_boccia_interfaces__action__ThrowBall_Result(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_Result(
  const boccia_interfaces__action__ThrowBall_Result * ros_message,
  eprosima::fastcdr::Cdr & cdr);

size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_Result(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_Result(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_Result)();

bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_Result(
  const boccia_interfaces__action__ThrowBall_Result * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_Result(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_Result * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool has_buffer_fields_boccia_interfaces__action__ThrowBall_Result();


using _ThrowBall_GetResult_Response__ros_msg_type = boccia_interfaces__action__ThrowBall_GetResult_Response;


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_boccia_interfaces__action__ThrowBall_GetResult_Response(
  const boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: status
  {
    cdr << ros_message->status;
  }

  // Field name: result
  {
    cdr_serialize_boccia_interfaces__action__ThrowBall_Result(
      &ros_message->result, cdr);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_boccia_interfaces__action__ThrowBall_GetResult_Response(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message)
{
  // Field name: status
  {
    cdr >> ros_message->status;
  }

  // Field name: result
  {
    cdr_deserialize_boccia_interfaces__action__ThrowBall_Result(cdr, &ros_message->result);
  }

  return true;
}  // NOLINT(readability/fn_size)


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Response(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_GetResult_Response__ros_msg_type * ros_message = static_cast<const _ThrowBall_GetResult_Response__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: status
  {
    size_t item_size = sizeof(ros_message->status);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: result
  current_alignment += get_serialized_size_boccia_interfaces__action__ThrowBall_Result(
    &(ros_message->result), current_alignment);

  return current_alignment - initial_alignment;
}


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Response(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;

  // Field name: status
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: result
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_boccia_interfaces__action__ThrowBall_Result(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }


  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_GetResult_Response;
    is_plain =
      (
      offsetof(DataType, result) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_GetResult_Response(
  const boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: status
  {
    cdr << ros_message->status;
  }

  // Field name: result
  {
    cdr_serialize_key_boccia_interfaces__action__ThrowBall_Result(
      &ros_message->result, cdr);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Response(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_GetResult_Response__ros_msg_type * ros_message = static_cast<const _ThrowBall_GetResult_Response__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;

  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: status
  {
    size_t item_size = sizeof(ros_message->status);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: result
  current_alignment += get_serialized_size_key_boccia_interfaces__action__ThrowBall_Result(
    &(ros_message->result), current_alignment);

  return current_alignment - initial_alignment;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Response(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;
  // Field name: status
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: result
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_boccia_interfaces__action__ThrowBall_Result(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_GetResult_Response;
    is_plain =
      (
      offsetof(DataType, result) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}


static bool _ThrowBall_GetResult_Response__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message = static_cast<const boccia_interfaces__action__ThrowBall_GetResult_Response *>(untyped_ros_message);
  (void)ros_message;
  return cdr_serialize_boccia_interfaces__action__ThrowBall_GetResult_Response(ros_message, cdr);
}

static bool _ThrowBall_GetResult_Response__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message = static_cast<boccia_interfaces__action__ThrowBall_GetResult_Response *>(untyped_ros_message);
  (void)ros_message;
  return cdr_deserialize_boccia_interfaces__action__ThrowBall_GetResult_Response(cdr, ros_message);
}

static uint32_t _ThrowBall_GetResult_Response__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Response(
      untyped_ros_message, 0));
}

static size_t _ThrowBall_GetResult_Response__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Response(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Response(
  const boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: status
  {
    cdr << ros_message->status;
  }

  // Field name: result
  {
    cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_Result(
      &ros_message->result, cdr, endpoint_info, serialization_context);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Response(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: status
  {
    cdr >> ros_message->status;
  }

  // Field name: result
  {
    cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_Result(cdr, &ros_message->result, endpoint_info, serialization_context);
  }

  return true;
}  // NOLINT(readability/fn_size)

static bool _ThrowBall_GetResult_Response__cdr_serialize_with_endpoint(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message =
    static_cast<const boccia_interfaces__action__ThrowBall_GetResult_Response *>(untyped_ros_message);
  return cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Response(
    ros_message, cdr, endpoint_info, serialization_context);
}

static bool _ThrowBall_GetResult_Response__cdr_deserialize_with_endpoint(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message =
    static_cast<boccia_interfaces__action__ThrowBall_GetResult_Response *>(untyped_ros_message);
  return cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Response(
    cdr, ros_message, endpoint_info, serialization_context);
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool has_buffer_fields_boccia_interfaces__action__ThrowBall_GetResult_Response()
{
  return
    has_buffer_fields_boccia_interfaces__action__ThrowBall_Result();
}

static message_type_support_callbacks_t __callbacks_ThrowBall_GetResult_Response = {
  "boccia_interfaces::action",
  "ThrowBall_GetResult_Response",
  _ThrowBall_GetResult_Response__cdr_serialize,
  _ThrowBall_GetResult_Response__cdr_deserialize,
  _ThrowBall_GetResult_Response__get_serialized_size,
  _ThrowBall_GetResult_Response__max_serialized_size,
  nullptr,
  has_buffer_fields_boccia_interfaces__action__ThrowBall_GetResult_Response(),
  _ThrowBall_GetResult_Response__cdr_serialize_with_endpoint,
  _ThrowBall_GetResult_Response__cdr_deserialize_with_endpoint
};

static rosidl_message_type_support_t _ThrowBall_GetResult_Response__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_ThrowBall_GetResult_Response,
  get_message_typesupport_handle_function,
  &boccia_interfaces__action__ThrowBall_GetResult_Response__get_type_hash,
  &boccia_interfaces__action__ThrowBall_GetResult_Response__get_type_description,
  &boccia_interfaces__action__ThrowBall_GetResult_Response__get_type_description_sources,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_GetResult_Response)() {
  return &_ThrowBall_GetResult_Response__type_support;
}

#if defined(__cplusplus)
}
#endif

// already included above
// #include <cassert>
// already included above
// #include <cstddef>
// already included above
// #include <limits>
// already included above
// #include <string>
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "rosidl_typesupport_fastrtps_c/serialization_helpers.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
// already included above
// #include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__struct.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__functions.h"
// already included above
// #include "fastcdr/Cdr.h"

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

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

// already included above
// #include "service_msgs/msg/detail/service_event_info__functions.h"  // info

// forward declare type support functions

bool cdr_serialize_boccia_interfaces__action__ThrowBall_GetResult_Request(
  const boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool cdr_deserialize_boccia_interfaces__action__ThrowBall_GetResult_Request(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message);

size_t get_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Request(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Request(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_GetResult_Request(
  const boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message,
  eprosima::fastcdr::Cdr & cdr);

size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Request(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Request(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_GetResult_Request)();

bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Request(
  const boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Request(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_GetResult_Request * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool has_buffer_fields_boccia_interfaces__action__ThrowBall_GetResult_Request();

bool cdr_serialize_boccia_interfaces__action__ThrowBall_GetResult_Response(
  const boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool cdr_deserialize_boccia_interfaces__action__ThrowBall_GetResult_Response(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message);

size_t get_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Response(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Response(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_GetResult_Response(
  const boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message,
  eprosima::fastcdr::Cdr & cdr);

size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Response(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Response(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_GetResult_Response)();

bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Response(
  const boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Response(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_GetResult_Response * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool has_buffer_fields_boccia_interfaces__action__ThrowBall_GetResult_Response();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_service_msgs__msg__ServiceEventInfo(
  const service_msgs__msg__ServiceEventInfo * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_service_msgs__msg__ServiceEventInfo(
  eprosima::fastcdr::Cdr & cdr,
  service_msgs__msg__ServiceEventInfo * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_service_msgs__msg__ServiceEventInfo(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_service_msgs__msg__ServiceEventInfo(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_key_service_msgs__msg__ServiceEventInfo(
  const service_msgs__msg__ServiceEventInfo * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_key_service_msgs__msg__ServiceEventInfo(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_key_service_msgs__msg__ServiceEventInfo(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, service_msgs, msg, ServiceEventInfo)();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_with_endpoint_service_msgs__msg__ServiceEventInfo(
  const service_msgs__msg__ServiceEventInfo * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_with_endpoint_service_msgs__msg__ServiceEventInfo(
  eprosima::fastcdr::Cdr & cdr,
  service_msgs__msg__ServiceEventInfo * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool has_buffer_fields_service_msgs__msg__ServiceEventInfo();


using _ThrowBall_GetResult_Event__ros_msg_type = boccia_interfaces__action__ThrowBall_GetResult_Event;


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_boccia_interfaces__action__ThrowBall_GetResult_Event(
  const boccia_interfaces__action__ThrowBall_GetResult_Event * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: info
  {
    cdr_serialize_service_msgs__msg__ServiceEventInfo(
      &ros_message->info, cdr);
  }

  // Field name: request
  {
    size_t size = ros_message->request.size;
    auto array_ptr = ros_message->request.data;
    if (size > 1) {
      fprintf(stderr, "array size exceeds upper bound\n");
      return false;
    }
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_boccia_interfaces__action__ThrowBall_GetResult_Request(
        &array_ptr[i], cdr);
    }
  }

  // Field name: response
  {
    size_t size = ros_message->response.size;
    auto array_ptr = ros_message->response.data;
    if (size > 1) {
      fprintf(stderr, "array size exceeds upper bound\n");
      return false;
    }
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_boccia_interfaces__action__ThrowBall_GetResult_Response(
        &array_ptr[i], cdr);
    }
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_boccia_interfaces__action__ThrowBall_GetResult_Event(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_GetResult_Event * ros_message)
{
  // Field name: info
  {
    cdr_deserialize_service_msgs__msg__ServiceEventInfo(cdr, &ros_message->info);
  }

  // Field name: request
  {
    uint32_t cdrSize;
    cdr >> cdrSize;
    size_t size = static_cast<size_t>(cdrSize);

    // Check there are at least 'size' remaining bytes in the CDR stream before resizing
    auto old_state = cdr.get_state();
    bool correct_size = cdr.jump(size);
    cdr.set_state(old_state);
    if (!correct_size) {
      fprintf(stderr, "sequence size exceeds remaining buffer\n");
      return false;
    }

    if (ros_message->request.data) {
      boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence__fini(&ros_message->request);
    }
    if (!boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence__init(&ros_message->request, size)) {
      fprintf(stderr, "failed to create array for field 'request'");
      return false;
    }
    auto array_ptr = ros_message->request.data;
    for (size_t i = 0; i < size; ++i) {
      cdr_deserialize_boccia_interfaces__action__ThrowBall_GetResult_Request(cdr, &array_ptr[i]);
    }
  }

  // Field name: response
  {
    uint32_t cdrSize;
    cdr >> cdrSize;
    size_t size = static_cast<size_t>(cdrSize);

    // Check there are at least 'size' remaining bytes in the CDR stream before resizing
    auto old_state = cdr.get_state();
    bool correct_size = cdr.jump(size);
    cdr.set_state(old_state);
    if (!correct_size) {
      fprintf(stderr, "sequence size exceeds remaining buffer\n");
      return false;
    }

    if (ros_message->response.data) {
      boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence__fini(&ros_message->response);
    }
    if (!boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence__init(&ros_message->response, size)) {
      fprintf(stderr, "failed to create array for field 'response'");
      return false;
    }
    auto array_ptr = ros_message->response.data;
    for (size_t i = 0; i < size; ++i) {
      cdr_deserialize_boccia_interfaces__action__ThrowBall_GetResult_Response(cdr, &array_ptr[i]);
    }
  }

  return true;
}  // NOLINT(readability/fn_size)


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Event(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_GetResult_Event__ros_msg_type * ros_message = static_cast<const _ThrowBall_GetResult_Event__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: info
  current_alignment += get_serialized_size_service_msgs__msg__ServiceEventInfo(
    &(ros_message->info), current_alignment);

  // Field name: request
  {
    size_t array_size = ros_message->request.size;
    auto array_ptr = ros_message->request.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Request(
        &array_ptr[index], current_alignment);
    }
  }

  // Field name: response
  {
    size_t array_size = ros_message->response.size;
    auto array_ptr = ros_message->response.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Response(
        &array_ptr[index], current_alignment);
    }
  }

  return current_alignment - initial_alignment;
}


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Event(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;

  // Field name: info
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_service_msgs__msg__ServiceEventInfo(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: request
  {
    size_t array_size = 1;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Request(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: response
  {
    size_t array_size = 1;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Response(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }


  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_GetResult_Event;
    is_plain =
      (
      offsetof(DataType, response) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_GetResult_Event(
  const boccia_interfaces__action__ThrowBall_GetResult_Event * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: info
  {
    cdr_serialize_key_service_msgs__msg__ServiceEventInfo(
      &ros_message->info, cdr);
  }

  // Field name: request
  {
    size_t size = ros_message->request.size;
    auto array_ptr = ros_message->request.data;
    if (size > 1) {
      fprintf(stderr, "array size exceeds upper bound\n");
      return false;
    }
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_key_boccia_interfaces__action__ThrowBall_GetResult_Request(
        &array_ptr[i], cdr);
    }
  }

  // Field name: response
  {
    size_t size = ros_message->response.size;
    auto array_ptr = ros_message->response.data;
    if (size > 1) {
      fprintf(stderr, "array size exceeds upper bound\n");
      return false;
    }
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_key_boccia_interfaces__action__ThrowBall_GetResult_Response(
        &array_ptr[i], cdr);
    }
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Event(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_GetResult_Event__ros_msg_type * ros_message = static_cast<const _ThrowBall_GetResult_Event__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;

  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: info
  current_alignment += get_serialized_size_key_service_msgs__msg__ServiceEventInfo(
    &(ros_message->info), current_alignment);

  // Field name: request
  {
    size_t array_size = ros_message->request.size;
    auto array_ptr = ros_message->request.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Request(
        &array_ptr[index], current_alignment);
    }
  }

  // Field name: response
  {
    size_t array_size = ros_message->response.size;
    auto array_ptr = ros_message->response.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Response(
        &array_ptr[index], current_alignment);
    }
  }

  return current_alignment - initial_alignment;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Event(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;
  // Field name: info
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_service_msgs__msg__ServiceEventInfo(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: request
  {
    size_t array_size = 1;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Request(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: response
  {
    size_t array_size = 1;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_boccia_interfaces__action__ThrowBall_GetResult_Response(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_GetResult_Event;
    is_plain =
      (
      offsetof(DataType, response) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}


static bool _ThrowBall_GetResult_Event__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_GetResult_Event * ros_message = static_cast<const boccia_interfaces__action__ThrowBall_GetResult_Event *>(untyped_ros_message);
  (void)ros_message;
  return cdr_serialize_boccia_interfaces__action__ThrowBall_GetResult_Event(ros_message, cdr);
}

static bool _ThrowBall_GetResult_Event__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_GetResult_Event * ros_message = static_cast<boccia_interfaces__action__ThrowBall_GetResult_Event *>(untyped_ros_message);
  (void)ros_message;
  return cdr_deserialize_boccia_interfaces__action__ThrowBall_GetResult_Event(cdr, ros_message);
}

static uint32_t _ThrowBall_GetResult_Event__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Event(
      untyped_ros_message, 0));
}

static size_t _ThrowBall_GetResult_Event__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_boccia_interfaces__action__ThrowBall_GetResult_Event(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Event(
  const boccia_interfaces__action__ThrowBall_GetResult_Event * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: info
  {
    cdr_serialize_with_endpoint_service_msgs__msg__ServiceEventInfo(
      &ros_message->info, cdr, endpoint_info, serialization_context);
  }

  // Field name: request
  {
    size_t size = ros_message->request.size;
    auto array_ptr = ros_message->request.data;
    if (size > 1) {
      fprintf(stderr, "array size exceeds upper bound\n");
      return false;
    }
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Request(
        &array_ptr[i], cdr, endpoint_info, serialization_context);
    }
  }

  // Field name: response
  {
    size_t size = ros_message->response.size;
    auto array_ptr = ros_message->response.data;
    if (size > 1) {
      fprintf(stderr, "array size exceeds upper bound\n");
      return false;
    }
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Response(
        &array_ptr[i], cdr, endpoint_info, serialization_context);
    }
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Event(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_GetResult_Event * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: info
  {
    cdr_deserialize_with_endpoint_service_msgs__msg__ServiceEventInfo(cdr, &ros_message->info, endpoint_info, serialization_context);
  }

  // Field name: request
  {
    uint32_t cdrSize;
    cdr >> cdrSize;
    size_t size = static_cast<size_t>(cdrSize);

    // Check there are at least 'size' remaining bytes in the CDR stream before resizing
    auto old_state = cdr.get_state();
    bool correct_size = cdr.jump(size);
    cdr.set_state(old_state);
    if (!correct_size) {
      fprintf(stderr, "sequence size exceeds remaining buffer\n");
      return false;
    }

    if (ros_message->request.data) {
      boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence__fini(&ros_message->request);
    }
    if (!boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence__init(&ros_message->request, size)) {
      fprintf(stderr, "failed to create array for field 'request'");
      return false;
    }
    auto array_ptr = ros_message->request.data;
    for (size_t i = 0; i < size; ++i) {
      cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Request(cdr, &array_ptr[i], endpoint_info, serialization_context);
    }
  }

  // Field name: response
  {
    uint32_t cdrSize;
    cdr >> cdrSize;
    size_t size = static_cast<size_t>(cdrSize);

    // Check there are at least 'size' remaining bytes in the CDR stream before resizing
    auto old_state = cdr.get_state();
    bool correct_size = cdr.jump(size);
    cdr.set_state(old_state);
    if (!correct_size) {
      fprintf(stderr, "sequence size exceeds remaining buffer\n");
      return false;
    }

    if (ros_message->response.data) {
      boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence__fini(&ros_message->response);
    }
    if (!boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence__init(&ros_message->response, size)) {
      fprintf(stderr, "failed to create array for field 'response'");
      return false;
    }
    auto array_ptr = ros_message->response.data;
    for (size_t i = 0; i < size; ++i) {
      cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Response(cdr, &array_ptr[i], endpoint_info, serialization_context);
    }
  }

  return true;
}  // NOLINT(readability/fn_size)

static bool _ThrowBall_GetResult_Event__cdr_serialize_with_endpoint(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_GetResult_Event * ros_message =
    static_cast<const boccia_interfaces__action__ThrowBall_GetResult_Event *>(untyped_ros_message);
  return cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Event(
    ros_message, cdr, endpoint_info, serialization_context);
}

static bool _ThrowBall_GetResult_Event__cdr_deserialize_with_endpoint(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_GetResult_Event * ros_message =
    static_cast<boccia_interfaces__action__ThrowBall_GetResult_Event *>(untyped_ros_message);
  return cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_GetResult_Event(
    cdr, ros_message, endpoint_info, serialization_context);
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool has_buffer_fields_boccia_interfaces__action__ThrowBall_GetResult_Event()
{
  return
    has_buffer_fields_service_msgs__msg__ServiceEventInfo() ||
    has_buffer_fields_boccia_interfaces__action__ThrowBall_GetResult_Request() ||
    has_buffer_fields_boccia_interfaces__action__ThrowBall_GetResult_Response();
}

static message_type_support_callbacks_t __callbacks_ThrowBall_GetResult_Event = {
  "boccia_interfaces::action",
  "ThrowBall_GetResult_Event",
  _ThrowBall_GetResult_Event__cdr_serialize,
  _ThrowBall_GetResult_Event__cdr_deserialize,
  _ThrowBall_GetResult_Event__get_serialized_size,
  _ThrowBall_GetResult_Event__max_serialized_size,
  nullptr,
  has_buffer_fields_boccia_interfaces__action__ThrowBall_GetResult_Event(),
  _ThrowBall_GetResult_Event__cdr_serialize_with_endpoint,
  _ThrowBall_GetResult_Event__cdr_deserialize_with_endpoint
};

static rosidl_message_type_support_t _ThrowBall_GetResult_Event__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_ThrowBall_GetResult_Event,
  get_message_typesupport_handle_function,
  &boccia_interfaces__action__ThrowBall_GetResult_Event__get_type_hash,
  &boccia_interfaces__action__ThrowBall_GetResult_Event__get_type_description,
  &boccia_interfaces__action__ThrowBall_GetResult_Event__get_type_description_sources,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_GetResult_Event)() {
  return &_ThrowBall_GetResult_Event__type_support;
}

#if defined(__cplusplus)
}
#endif

// already included above
// #include "rosidl_typesupport_fastrtps_cpp/service_type_support.h"
// already included above
// #include "rosidl_typesupport_cpp/service_type_support.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
// already included above
// #include "boccia_interfaces/action/throw_ball.h"

#if defined(__cplusplus)
extern "C"
{
#endif

static service_type_support_callbacks_t ThrowBall_GetResult__callbacks = {
  "boccia_interfaces::action",
  "ThrowBall_GetResult",
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_GetResult_Request)(),
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_GetResult_Response)(),
};

static rosidl_service_type_support_t ThrowBall_GetResult__handle = {
  rosidl_typesupport_fastrtps_c__identifier,
  &ThrowBall_GetResult__callbacks,
  get_service_typesupport_handle_function,
  &_ThrowBall_GetResult_Request__type_support,
  &_ThrowBall_GetResult_Response__type_support,
  &_ThrowBall_GetResult_Event__type_support,
  ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_CREATE_EVENT_MESSAGE_SYMBOL_NAME(
    rosidl_typesupport_c,
    boccia_interfaces,
    action,
    ThrowBall_GetResult
  ),
  ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_DESTROY_EVENT_MESSAGE_SYMBOL_NAME(
    rosidl_typesupport_c,
    boccia_interfaces,
    action,
    ThrowBall_GetResult
  ),
  &boccia_interfaces__action__ThrowBall_GetResult__get_type_hash,
  &boccia_interfaces__action__ThrowBall_GetResult__get_type_description,
  &boccia_interfaces__action__ThrowBall_GetResult__get_type_description_sources,
};

const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_GetResult)() {
  return &ThrowBall_GetResult__handle;
}

#if defined(__cplusplus)
}
#endif

// already included above
// #include <cassert>
// already included above
// #include <cstddef>
// already included above
// #include <limits>
// already included above
// #include <string>
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "rosidl_typesupport_fastrtps_c/serialization_helpers.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
// already included above
// #include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__struct.h"
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__functions.h"
// already included above
// #include "fastcdr/Cdr.h"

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

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

// already included above
// #include "boccia_interfaces/action/detail/throw_ball__functions.h"  // feedback
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__functions.h"  // goal_id

// forward declare type support functions

bool cdr_serialize_boccia_interfaces__action__ThrowBall_Feedback(
  const boccia_interfaces__action__ThrowBall_Feedback * ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool cdr_deserialize_boccia_interfaces__action__ThrowBall_Feedback(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_Feedback * ros_message);

size_t get_serialized_size_boccia_interfaces__action__ThrowBall_Feedback(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_boccia_interfaces__action__ThrowBall_Feedback(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_Feedback(
  const boccia_interfaces__action__ThrowBall_Feedback * ros_message,
  eprosima::fastcdr::Cdr & cdr);

size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_Feedback(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_Feedback(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_Feedback)();

bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_Feedback(
  const boccia_interfaces__action__ThrowBall_Feedback * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_Feedback(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_Feedback * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

bool has_buffer_fields_boccia_interfaces__action__ThrowBall_Feedback();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_unique_identifier_msgs__msg__UUID(
  const unique_identifier_msgs__msg__UUID * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_unique_identifier_msgs__msg__UUID(
  eprosima::fastcdr::Cdr & cdr,
  unique_identifier_msgs__msg__UUID * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_unique_identifier_msgs__msg__UUID(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_unique_identifier_msgs__msg__UUID(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_key_unique_identifier_msgs__msg__UUID(
  const unique_identifier_msgs__msg__UUID * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_key_unique_identifier_msgs__msg__UUID(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_key_unique_identifier_msgs__msg__UUID(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, unique_identifier_msgs, msg, UUID)();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_with_endpoint_unique_identifier_msgs__msg__UUID(
  const unique_identifier_msgs__msg__UUID * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_with_endpoint_unique_identifier_msgs__msg__UUID(
  eprosima::fastcdr::Cdr & cdr,
  unique_identifier_msgs__msg__UUID * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool has_buffer_fields_unique_identifier_msgs__msg__UUID();


using _ThrowBall_FeedbackMessage__ros_msg_type = boccia_interfaces__action__ThrowBall_FeedbackMessage;


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_boccia_interfaces__action__ThrowBall_FeedbackMessage(
  const boccia_interfaces__action__ThrowBall_FeedbackMessage * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: goal_id
  {
    cdr_serialize_unique_identifier_msgs__msg__UUID(
      &ros_message->goal_id, cdr);
  }

  // Field name: feedback
  {
    cdr_serialize_boccia_interfaces__action__ThrowBall_Feedback(
      &ros_message->feedback, cdr);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_boccia_interfaces__action__ThrowBall_FeedbackMessage(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_FeedbackMessage * ros_message)
{
  // Field name: goal_id
  {
    cdr_deserialize_unique_identifier_msgs__msg__UUID(cdr, &ros_message->goal_id);
  }

  // Field name: feedback
  {
    cdr_deserialize_boccia_interfaces__action__ThrowBall_Feedback(cdr, &ros_message->feedback);
  }

  return true;
}  // NOLINT(readability/fn_size)


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_boccia_interfaces__action__ThrowBall_FeedbackMessage(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_FeedbackMessage__ros_msg_type * ros_message = static_cast<const _ThrowBall_FeedbackMessage__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: goal_id
  current_alignment += get_serialized_size_unique_identifier_msgs__msg__UUID(
    &(ros_message->goal_id), current_alignment);

  // Field name: feedback
  current_alignment += get_serialized_size_boccia_interfaces__action__ThrowBall_Feedback(
    &(ros_message->feedback), current_alignment);

  return current_alignment - initial_alignment;
}


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_boccia_interfaces__action__ThrowBall_FeedbackMessage(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;

  // Field name: goal_id
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_unique_identifier_msgs__msg__UUID(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: feedback
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_boccia_interfaces__action__ThrowBall_Feedback(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }


  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_FeedbackMessage;
    is_plain =
      (
      offsetof(DataType, feedback) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_key_boccia_interfaces__action__ThrowBall_FeedbackMessage(
  const boccia_interfaces__action__ThrowBall_FeedbackMessage * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: goal_id
  {
    cdr_serialize_key_unique_identifier_msgs__msg__UUID(
      &ros_message->goal_id, cdr);
  }

  // Field name: feedback
  {
    cdr_serialize_key_boccia_interfaces__action__ThrowBall_Feedback(
      &ros_message->feedback, cdr);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_key_boccia_interfaces__action__ThrowBall_FeedbackMessage(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThrowBall_FeedbackMessage__ros_msg_type * ros_message = static_cast<const _ThrowBall_FeedbackMessage__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;

  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: goal_id
  current_alignment += get_serialized_size_key_unique_identifier_msgs__msg__UUID(
    &(ros_message->goal_id), current_alignment);

  // Field name: feedback
  current_alignment += get_serialized_size_key_boccia_interfaces__action__ThrowBall_Feedback(
    &(ros_message->feedback), current_alignment);

  return current_alignment - initial_alignment;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_key_boccia_interfaces__action__ThrowBall_FeedbackMessage(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;
  // Field name: goal_id
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_unique_identifier_msgs__msg__UUID(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: feedback
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_boccia_interfaces__action__ThrowBall_Feedback(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__action__ThrowBall_FeedbackMessage;
    is_plain =
      (
      offsetof(DataType, feedback) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}


static bool _ThrowBall_FeedbackMessage__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_FeedbackMessage * ros_message = static_cast<const boccia_interfaces__action__ThrowBall_FeedbackMessage *>(untyped_ros_message);
  (void)ros_message;
  return cdr_serialize_boccia_interfaces__action__ThrowBall_FeedbackMessage(ros_message, cdr);
}

static bool _ThrowBall_FeedbackMessage__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_FeedbackMessage * ros_message = static_cast<boccia_interfaces__action__ThrowBall_FeedbackMessage *>(untyped_ros_message);
  (void)ros_message;
  return cdr_deserialize_boccia_interfaces__action__ThrowBall_FeedbackMessage(cdr, ros_message);
}

static uint32_t _ThrowBall_FeedbackMessage__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_boccia_interfaces__action__ThrowBall_FeedbackMessage(
      untyped_ros_message, 0));
}

static size_t _ThrowBall_FeedbackMessage__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_boccia_interfaces__action__ThrowBall_FeedbackMessage(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_FeedbackMessage(
  const boccia_interfaces__action__ThrowBall_FeedbackMessage * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: goal_id
  {
    cdr_serialize_with_endpoint_unique_identifier_msgs__msg__UUID(
      &ros_message->goal_id, cdr, endpoint_info, serialization_context);
  }

  // Field name: feedback
  {
    cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_Feedback(
      &ros_message->feedback, cdr, endpoint_info, serialization_context);
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_FeedbackMessage(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__action__ThrowBall_FeedbackMessage * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: goal_id
  {
    cdr_deserialize_with_endpoint_unique_identifier_msgs__msg__UUID(cdr, &ros_message->goal_id, endpoint_info, serialization_context);
  }

  // Field name: feedback
  {
    cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_Feedback(cdr, &ros_message->feedback, endpoint_info, serialization_context);
  }

  return true;
}  // NOLINT(readability/fn_size)

static bool _ThrowBall_FeedbackMessage__cdr_serialize_with_endpoint(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__action__ThrowBall_FeedbackMessage * ros_message =
    static_cast<const boccia_interfaces__action__ThrowBall_FeedbackMessage *>(untyped_ros_message);
  return cdr_serialize_with_endpoint_boccia_interfaces__action__ThrowBall_FeedbackMessage(
    ros_message, cdr, endpoint_info, serialization_context);
}

static bool _ThrowBall_FeedbackMessage__cdr_deserialize_with_endpoint(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__action__ThrowBall_FeedbackMessage * ros_message =
    static_cast<boccia_interfaces__action__ThrowBall_FeedbackMessage *>(untyped_ros_message);
  return cdr_deserialize_with_endpoint_boccia_interfaces__action__ThrowBall_FeedbackMessage(
    cdr, ros_message, endpoint_info, serialization_context);
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool has_buffer_fields_boccia_interfaces__action__ThrowBall_FeedbackMessage()
{
  return
    has_buffer_fields_unique_identifier_msgs__msg__UUID() ||
    has_buffer_fields_boccia_interfaces__action__ThrowBall_Feedback();
}

static message_type_support_callbacks_t __callbacks_ThrowBall_FeedbackMessage = {
  "boccia_interfaces::action",
  "ThrowBall_FeedbackMessage",
  _ThrowBall_FeedbackMessage__cdr_serialize,
  _ThrowBall_FeedbackMessage__cdr_deserialize,
  _ThrowBall_FeedbackMessage__get_serialized_size,
  _ThrowBall_FeedbackMessage__max_serialized_size,
  nullptr,
  has_buffer_fields_boccia_interfaces__action__ThrowBall_FeedbackMessage(),
  _ThrowBall_FeedbackMessage__cdr_serialize_with_endpoint,
  _ThrowBall_FeedbackMessage__cdr_deserialize_with_endpoint
};

static rosidl_message_type_support_t _ThrowBall_FeedbackMessage__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_ThrowBall_FeedbackMessage,
  get_message_typesupport_handle_function,
  &boccia_interfaces__action__ThrowBall_FeedbackMessage__get_type_hash,
  &boccia_interfaces__action__ThrowBall_FeedbackMessage__get_type_description,
  &boccia_interfaces__action__ThrowBall_FeedbackMessage__get_type_description_sources,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, action, ThrowBall_FeedbackMessage)() {
  return &_ThrowBall_FeedbackMessage__type_support;
}

#if defined(__cplusplus)
}
#endif
