// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from boccia_interfaces:msg/Score.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "boccia_interfaces/msg/detail/score__rosidl_typesupport_introspection_c.h"
#include "boccia_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "boccia_interfaces/msg/detail/score__functions.h"
#include "boccia_interfaces/msg/detail/score__struct.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/header.h"
// Member `header`
#include "std_msgs/msg/detail/header__rosidl_typesupport_introspection_c.h"
// Member `jack_position`
#include "geometry_msgs/msg/point.h"
// Member `jack_position`
#include "geometry_msgs/msg/detail/point__rosidl_typesupport_introspection_c.h"
// Member `balls`
#include "boccia_interfaces/msg/ball.h"
// Member `balls`
#include "boccia_interfaces/msg/detail/ball__rosidl_typesupport_introspection_c.h"
// Member `distances`
#include "rosidl_runtime_c/primitives_sequence_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  boccia_interfaces__msg__Score__init(message_memory);
}

void boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_fini_function(void * message_memory)
{
  boccia_interfaces__msg__Score__fini(message_memory);
}

size_t boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__size_function__Score__balls(
  const void * untyped_member)
{
  const boccia_interfaces__msg__Ball__Sequence * member =
    (const boccia_interfaces__msg__Ball__Sequence *)(untyped_member);
  return member->size;
}

const void * boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__get_const_function__Score__balls(
  const void * untyped_member, size_t index)
{
  const boccia_interfaces__msg__Ball__Sequence * member =
    (const boccia_interfaces__msg__Ball__Sequence *)(untyped_member);
  return &member->data[index];
}

void * boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__get_function__Score__balls(
  void * untyped_member, size_t index)
{
  boccia_interfaces__msg__Ball__Sequence * member =
    (boccia_interfaces__msg__Ball__Sequence *)(untyped_member);
  return &member->data[index];
}

void boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__fetch_function__Score__balls(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const boccia_interfaces__msg__Ball * item =
    ((const boccia_interfaces__msg__Ball *)
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__get_const_function__Score__balls(untyped_member, index));
  boccia_interfaces__msg__Ball * value =
    (boccia_interfaces__msg__Ball *)(untyped_value);
  *value = *item;
}

void boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__assign_function__Score__balls(
  void * untyped_member, size_t index, const void * untyped_value)
{
  boccia_interfaces__msg__Ball * item =
    ((boccia_interfaces__msg__Ball *)
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__get_function__Score__balls(untyped_member, index));
  const boccia_interfaces__msg__Ball * value =
    (const boccia_interfaces__msg__Ball *)(untyped_value);
  *item = *value;
}

bool boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__resize_function__Score__balls(
  void * untyped_member, size_t size)
{
  boccia_interfaces__msg__Ball__Sequence * member =
    (boccia_interfaces__msg__Ball__Sequence *)(untyped_member);
  boccia_interfaces__msg__Ball__Sequence__fini(member);
  return boccia_interfaces__msg__Ball__Sequence__init(member, size);
}

size_t boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__size_function__Score__distances(
  const void * untyped_member)
{
  const rosidl_runtime_c__float__Sequence * member =
    (const rosidl_runtime_c__float__Sequence *)(untyped_member);
  return member->size;
}

const void * boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__get_const_function__Score__distances(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__float__Sequence * member =
    (const rosidl_runtime_c__float__Sequence *)(untyped_member);
  return &member->data[index];
}

void * boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__get_function__Score__distances(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__float__Sequence * member =
    (rosidl_runtime_c__float__Sequence *)(untyped_member);
  return &member->data[index];
}

void boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__fetch_function__Score__distances(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const float * item =
    ((const float *)
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__get_const_function__Score__distances(untyped_member, index));
  float * value =
    (float *)(untyped_value);
  *value = *item;
}

void boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__assign_function__Score__distances(
  void * untyped_member, size_t index, const void * untyped_value)
{
  float * item =
    ((float *)
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__get_function__Score__distances(untyped_member, index));
  const float * value =
    (const float *)(untyped_value);
  *item = *value;
}

bool boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__resize_function__Score__distances(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__float__Sequence * member =
    (rosidl_runtime_c__float__Sequence *)(untyped_member);
  rosidl_runtime_c__float__Sequence__fini(member);
  return rosidl_runtime_c__float__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_message_member_array[6] = {
  {
    "header",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces__msg__Score, header),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL,  // resize(index) function pointer
    false  // is_rosidl_buffer
  },
  {
    "jack_found",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces__msg__Score, jack_found),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL,  // resize(index) function pointer
    false  // is_rosidl_buffer
  },
  {
    "jack_position",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces__msg__Score, jack_position),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL,  // resize(index) function pointer
    false  // is_rosidl_buffer
  },
  {
    "balls",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is key
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces__msg__Score, balls),  // bytes offset in struct
    NULL,  // default value
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__size_function__Score__balls,  // size() function pointer
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__get_const_function__Score__balls,  // get_const(index) function pointer
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__get_function__Score__balls,  // get(index) function pointer
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__fetch_function__Score__balls,  // fetch(index, &value) function pointer
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__assign_function__Score__balls,  // assign(index, value) function pointer
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__resize_function__Score__balls,  // resize(index) function pointer
    false  // is_rosidl_buffer
  },
  {
    "distances",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces__msg__Score, distances),  // bytes offset in struct
    NULL,  // default value
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__size_function__Score__distances,  // size() function pointer
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__get_const_function__Score__distances,  // get_const(index) function pointer
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__get_function__Score__distances,  // get(index) function pointer
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__fetch_function__Score__distances,  // fetch(index, &value) function pointer
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__assign_function__Score__distances,  // assign(index, value) function pointer
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__resize_function__Score__distances,  // resize(index) function pointer
    false  // is_rosidl_buffer
  },
  {
    "closest_type",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces__msg__Score, closest_type),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL,  // resize(index) function pointer
    false  // is_rosidl_buffer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_message_members = {
  "boccia_interfaces__msg",  // message namespace
  "Score",  // message name
  6,  // number of fields
  sizeof(boccia_interfaces__msg__Score),
  false,  // has_any_key_member_
  boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_message_member_array,  // message members
  boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_init_function,  // function to initialize message memory (memory has to be allocated)
  boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_message_type_support_handle = {
  0,
  &boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_message_members,
  get_message_typesupport_handle_function,
  &boccia_interfaces__msg__Score__get_type_hash,
  &boccia_interfaces__msg__Score__get_type_description,
  &boccia_interfaces__msg__Score__get_type_description_sources,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_boccia_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, boccia_interfaces, msg, Score)() {
  boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, std_msgs, msg, Header)();
  boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_message_member_array[2].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Point)();
  boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_message_member_array[3].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, boccia_interfaces, msg, Ball)();
  if (!boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_message_type_support_handle.typesupport_identifier) {
    boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &boccia_interfaces__msg__Score__rosidl_typesupport_introspection_c__Score_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
