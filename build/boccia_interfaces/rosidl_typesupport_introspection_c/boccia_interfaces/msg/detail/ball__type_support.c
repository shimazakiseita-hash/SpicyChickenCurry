// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from boccia_interfaces:msg/Ball.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "boccia_interfaces/msg/detail/ball__rosidl_typesupport_introspection_c.h"
#include "boccia_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "boccia_interfaces/msg/detail/ball__functions.h"
#include "boccia_interfaces/msg/detail/ball__struct.h"


// Include directives for member types
// Member `position`
#include "geometry_msgs/msg/point.h"
// Member `position`
#include "geometry_msgs/msg/detail/point__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  boccia_interfaces__msg__Ball__init(message_memory);
}

void boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_fini_function(void * message_memory)
{
  boccia_interfaces__msg__Ball__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_message_member_array[5] = {
  {
    "type",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces__msg__Ball, type),  // bytes offset in struct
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
    "id",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces__msg__Ball, id),  // bytes offset in struct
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
    "position",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces__msg__Ball, position),  // bytes offset in struct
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
    "diameter",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces__msg__Ball, diameter),  // bytes offset in struct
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
    "confidence",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces__msg__Ball, confidence),  // bytes offset in struct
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

static const rosidl_typesupport_introspection_c__MessageMembers boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_message_members = {
  "boccia_interfaces__msg",  // message namespace
  "Ball",  // message name
  5,  // number of fields
  sizeof(boccia_interfaces__msg__Ball),
  false,  // has_any_key_member_
  boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_message_member_array,  // message members
  boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_init_function,  // function to initialize message memory (memory has to be allocated)
  boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_message_type_support_handle = {
  0,
  &boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_message_members,
  get_message_typesupport_handle_function,
  &boccia_interfaces__msg__Ball__get_type_hash,
  &boccia_interfaces__msg__Ball__get_type_description,
  &boccia_interfaces__msg__Ball__get_type_description_sources,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_boccia_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, boccia_interfaces, msg, Ball)() {
  boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_message_member_array[2].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Point)();
  if (!boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_message_type_support_handle.typesupport_identifier) {
    boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &boccia_interfaces__msg__Ball__rosidl_typesupport_introspection_c__Ball_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
