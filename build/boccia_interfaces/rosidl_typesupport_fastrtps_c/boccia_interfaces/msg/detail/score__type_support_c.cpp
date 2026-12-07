// generated from rosidl_typesupport_fastrtps_c/resource/idl__type_support_c.cpp.em
// with input from boccia_interfaces:msg/Score.idl
// generated code does not contain a copyright notice
#include "boccia_interfaces/msg/detail/score__rosidl_typesupport_fastrtps_c.h"


#include <cassert>
#include <cstddef>
#include <limits>
#include <string>
#include "rosidl_typesupport_fastrtps_c/identifier.h"
#include "rosidl_typesupport_fastrtps_c/serialization_helpers.hpp"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
#include "boccia_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "boccia_interfaces/msg/detail/score__struct.h"
#include "boccia_interfaces/msg/detail/score__functions.h"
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

#include "boccia_interfaces/msg/detail/ball__functions.h"  // balls
#include "geometry_msgs/msg/detail/point__functions.h"  // jack_position
#include "rosidl_runtime_c/primitives_sequence.h"  // distances
#include "rosidl_runtime_c/primitives_sequence_functions.h"  // distances
#include "std_msgs/msg/detail/header__functions.h"  // header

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

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_std_msgs__msg__Header(
  const std_msgs__msg__Header * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_std_msgs__msg__Header(
  eprosima::fastcdr::Cdr & cdr,
  std_msgs__msg__Header * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_std_msgs__msg__Header(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_std_msgs__msg__Header(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_key_std_msgs__msg__Header(
  const std_msgs__msg__Header * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t get_serialized_size_key_std_msgs__msg__Header(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
size_t max_serialized_size_key_std_msgs__msg__Header(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, std_msgs, msg, Header)();

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_serialize_with_endpoint_std_msgs__msg__Header(
  const std_msgs__msg__Header * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool cdr_deserialize_with_endpoint_std_msgs__msg__Header(
  eprosima::fastcdr::Cdr & cdr,
  std_msgs__msg__Header * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_boccia_interfaces
bool has_buffer_fields_std_msgs__msg__Header();


using _Score__ros_msg_type = boccia_interfaces__msg__Score;


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_boccia_interfaces__msg__Score(
  const boccia_interfaces__msg__Score * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: header
  {
    cdr_serialize_std_msgs__msg__Header(
      &ros_message->header, cdr);
  }

  // Field name: jack_found
  {
    cdr << (ros_message->jack_found ? true : false);
  }

  // Field name: jack_position
  {
    cdr_serialize_geometry_msgs__msg__Point(
      &ros_message->jack_position, cdr);
  }

  // Field name: balls
  {
    size_t size = ros_message->balls.size;
    auto array_ptr = ros_message->balls.data;
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_boccia_interfaces__msg__Ball(
        &array_ptr[i], cdr);
    }
  }

  // Field name: distances
  {
    size_t size = ros_message->distances.size;
    auto array_ptr = ros_message->distances.data;
    cdr << static_cast<uint32_t>(size);
    cdr.serialize_array(array_ptr, size);
  }

  // Field name: closest_type
  {
    cdr << ros_message->closest_type;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_boccia_interfaces__msg__Score(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__msg__Score * ros_message)
{
  // Field name: header
  {
    cdr_deserialize_std_msgs__msg__Header(cdr, &ros_message->header);
  }

  // Field name: jack_found
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->jack_found = tmp ? true : false;
  }

  // Field name: jack_position
  {
    cdr_deserialize_geometry_msgs__msg__Point(cdr, &ros_message->jack_position);
  }

  // Field name: balls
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

    if (ros_message->balls.data) {
      boccia_interfaces__msg__Ball__Sequence__fini(&ros_message->balls);
    }
    if (!boccia_interfaces__msg__Ball__Sequence__init(&ros_message->balls, size)) {
      fprintf(stderr, "failed to create array for field 'balls'");
      return false;
    }
    auto array_ptr = ros_message->balls.data;
    for (size_t i = 0; i < size; ++i) {
      cdr_deserialize_boccia_interfaces__msg__Ball(cdr, &array_ptr[i]);
    }
  }

  // Field name: distances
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

    if (ros_message->distances.data) {
      rosidl_runtime_c__float__Sequence__fini(&ros_message->distances);
    }
    if (!rosidl_runtime_c__float__Sequence__init(&ros_message->distances, size)) {
      fprintf(stderr, "failed to create array for field 'distances'");
      return false;
    }
    auto array_ptr = ros_message->distances.data;
    cdr.deserialize_array(array_ptr, size);
  }

  // Field name: closest_type
  {
    cdr >> ros_message->closest_type;
  }

  return true;
}  // NOLINT(readability/fn_size)


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_boccia_interfaces__msg__Score(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _Score__ros_msg_type * ros_message = static_cast<const _Score__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: header
  current_alignment += get_serialized_size_std_msgs__msg__Header(
    &(ros_message->header), current_alignment);

  // Field name: jack_found
  {
    size_t item_size = sizeof(ros_message->jack_found);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: jack_position
  current_alignment += get_serialized_size_geometry_msgs__msg__Point(
    &(ros_message->jack_position), current_alignment);

  // Field name: balls
  {
    size_t array_size = ros_message->balls.size;
    auto array_ptr = ros_message->balls.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_boccia_interfaces__msg__Ball(
        &array_ptr[index], current_alignment);
    }
  }

  // Field name: distances
  {
    size_t array_size = ros_message->distances.size;
    auto array_ptr = ros_message->distances.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    (void)array_ptr;
    size_t item_size = sizeof(array_ptr[0]);
    current_alignment += array_size * item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: closest_type
  {
    size_t item_size = sizeof(ros_message->closest_type);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_boccia_interfaces__msg__Score(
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

  // Field name: header
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_std_msgs__msg__Header(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: jack_found
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: jack_position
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

  // Field name: balls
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

  // Field name: distances
  {
    size_t array_size = 0;
    full_bounded = false;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Field name: closest_type
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }


  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__msg__Score;
    is_plain =
      (
      offsetof(DataType, closest_type) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_key_boccia_interfaces__msg__Score(
  const boccia_interfaces__msg__Score * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: header
  {
    cdr_serialize_key_std_msgs__msg__Header(
      &ros_message->header, cdr);
  }

  // Field name: jack_found
  {
    cdr << (ros_message->jack_found ? true : false);
  }

  // Field name: jack_position
  {
    cdr_serialize_key_geometry_msgs__msg__Point(
      &ros_message->jack_position, cdr);
  }

  // Field name: balls
  {
    size_t size = ros_message->balls.size;
    auto array_ptr = ros_message->balls.data;
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_key_boccia_interfaces__msg__Ball(
        &array_ptr[i], cdr);
    }
  }

  // Field name: distances
  {
    size_t size = ros_message->distances.size;
    auto array_ptr = ros_message->distances.data;
    cdr << static_cast<uint32_t>(size);
    cdr.serialize_array(array_ptr, size);
  }

  // Field name: closest_type
  {
    cdr << ros_message->closest_type;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t get_serialized_size_key_boccia_interfaces__msg__Score(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _Score__ros_msg_type * ros_message = static_cast<const _Score__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;

  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: header
  current_alignment += get_serialized_size_key_std_msgs__msg__Header(
    &(ros_message->header), current_alignment);

  // Field name: jack_found
  {
    size_t item_size = sizeof(ros_message->jack_found);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: jack_position
  current_alignment += get_serialized_size_key_geometry_msgs__msg__Point(
    &(ros_message->jack_position), current_alignment);

  // Field name: balls
  {
    size_t array_size = ros_message->balls.size;
    auto array_ptr = ros_message->balls.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_key_boccia_interfaces__msg__Ball(
        &array_ptr[index], current_alignment);
    }
  }

  // Field name: distances
  {
    size_t array_size = ros_message->distances.size;
    auto array_ptr = ros_message->distances.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    (void)array_ptr;
    size_t item_size = sizeof(array_ptr[0]);
    current_alignment += array_size * item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: closest_type
  {
    size_t item_size = sizeof(ros_message->closest_type);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
size_t max_serialized_size_key_boccia_interfaces__msg__Score(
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
  // Field name: header
  {
    size_t array_size = 1;
    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_key_std_msgs__msg__Header(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Field name: jack_found
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: jack_position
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

  // Field name: balls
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

  // Field name: distances
  {
    size_t array_size = 0;
    full_bounded = false;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Field name: closest_type
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = boccia_interfaces__msg__Score;
    is_plain =
      (
      offsetof(DataType, closest_type) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}


static bool _Score__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__msg__Score * ros_message = static_cast<const boccia_interfaces__msg__Score *>(untyped_ros_message);
  (void)ros_message;
  return cdr_serialize_boccia_interfaces__msg__Score(ros_message, cdr);
}

static bool _Score__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__msg__Score * ros_message = static_cast<boccia_interfaces__msg__Score *>(untyped_ros_message);
  (void)ros_message;
  return cdr_deserialize_boccia_interfaces__msg__Score(cdr, ros_message);
}

static uint32_t _Score__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_boccia_interfaces__msg__Score(
      untyped_ros_message, 0));
}

static size_t _Score__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_boccia_interfaces__msg__Score(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_serialize_with_endpoint_boccia_interfaces__msg__Score(
  const boccia_interfaces__msg__Score * ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: header
  {
    cdr_serialize_with_endpoint_std_msgs__msg__Header(
      &ros_message->header, cdr, endpoint_info, serialization_context);
  }

  // Field name: jack_found
  {
    cdr << (ros_message->jack_found ? true : false);
  }

  // Field name: jack_position
  {
    cdr_serialize_with_endpoint_geometry_msgs__msg__Point(
      &ros_message->jack_position, cdr, endpoint_info, serialization_context);
  }

  // Field name: balls
  {
    size_t size = ros_message->balls.size;
    auto array_ptr = ros_message->balls.data;
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      cdr_serialize_with_endpoint_boccia_interfaces__msg__Ball(
        &array_ptr[i], cdr, endpoint_info, serialization_context);
    }
  }

  // Field name: distances
  {
    size_t size = ros_message->distances.size;
    auto array_ptr = ros_message->distances.data;
    cdr << static_cast<uint32_t>(size);
    cdr.serialize_array(array_ptr, size);
  }

  // Field name: closest_type
  {
    cdr << ros_message->closest_type;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool cdr_deserialize_with_endpoint_boccia_interfaces__msg__Score(
  eprosima::fastcdr::Cdr & cdr,
  boccia_interfaces__msg__Score * ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  (void)ros_message;
  (void)endpoint_info;
  (void)serialization_context;
  // Field name: header
  {
    cdr_deserialize_with_endpoint_std_msgs__msg__Header(cdr, &ros_message->header, endpoint_info, serialization_context);
  }

  // Field name: jack_found
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->jack_found = tmp ? true : false;
  }

  // Field name: jack_position
  {
    cdr_deserialize_with_endpoint_geometry_msgs__msg__Point(cdr, &ros_message->jack_position, endpoint_info, serialization_context);
  }

  // Field name: balls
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

    if (ros_message->balls.data) {
      boccia_interfaces__msg__Ball__Sequence__fini(&ros_message->balls);
    }
    if (!boccia_interfaces__msg__Ball__Sequence__init(&ros_message->balls, size)) {
      fprintf(stderr, "failed to create array for field 'balls'");
      return false;
    }
    auto array_ptr = ros_message->balls.data;
    for (size_t i = 0; i < size; ++i) {
      cdr_deserialize_with_endpoint_boccia_interfaces__msg__Ball(cdr, &array_ptr[i], endpoint_info, serialization_context);
    }
  }

  // Field name: distances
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

    if (ros_message->distances.data) {
      rosidl_runtime_c__float__Sequence__fini(&ros_message->distances);
    }
    if (!rosidl_runtime_c__float__Sequence__init(&ros_message->distances, size)) {
      fprintf(stderr, "failed to create array for field 'distances'");
      return false;
    }
    auto array_ptr = ros_message->distances.data;
    cdr.deserialize_array(array_ptr, size);
  }

  // Field name: closest_type
  {
    cdr >> ros_message->closest_type;
  }

  return true;
}  // NOLINT(readability/fn_size)

static bool _Score__cdr_serialize_with_endpoint(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const boccia_interfaces__msg__Score * ros_message =
    static_cast<const boccia_interfaces__msg__Score *>(untyped_ros_message);
  return cdr_serialize_with_endpoint_boccia_interfaces__msg__Score(
    ros_message, cdr, endpoint_info, serialization_context);
}

static bool _Score__cdr_deserialize_with_endpoint(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message,
  const rmw_topic_endpoint_info_t & endpoint_info,
  const rosidl_typesupport_fastrtps_cpp::BufferSerializationContext & serialization_context)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  boccia_interfaces__msg__Score * ros_message =
    static_cast<boccia_interfaces__msg__Score *>(untyped_ros_message);
  return cdr_deserialize_with_endpoint_boccia_interfaces__msg__Score(
    cdr, ros_message, endpoint_info, serialization_context);
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_boccia_interfaces
bool has_buffer_fields_boccia_interfaces__msg__Score()
{
  return
    has_buffer_fields_std_msgs__msg__Header() ||
    has_buffer_fields_geometry_msgs__msg__Point() ||
    has_buffer_fields_boccia_interfaces__msg__Ball();
}

static message_type_support_callbacks_t __callbacks_Score = {
  "boccia_interfaces::msg",
  "Score",
  _Score__cdr_serialize,
  _Score__cdr_deserialize,
  _Score__get_serialized_size,
  _Score__max_serialized_size,
  nullptr,
  has_buffer_fields_boccia_interfaces__msg__Score(),
  _Score__cdr_serialize_with_endpoint,
  _Score__cdr_deserialize_with_endpoint
};

static rosidl_message_type_support_t _Score__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_Score,
  get_message_typesupport_handle_function,
  &boccia_interfaces__msg__Score__get_type_hash,
  &boccia_interfaces__msg__Score__get_type_description,
  &boccia_interfaces__msg__Score__get_type_description_sources,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, boccia_interfaces, msg, Score)() {
  return &_Score__type_support;
}

#if defined(__cplusplus)
}
#endif
