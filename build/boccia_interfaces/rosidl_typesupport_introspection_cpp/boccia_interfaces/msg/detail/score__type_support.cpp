// generated from rosidl_typesupport_introspection_cpp/resource/idl__type_support.cpp.em
// with input from boccia_interfaces:msg/Score.idl
// generated code does not contain a copyright notice

#include "array"
#include "cstddef"
#include "string"
#include "vector"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_interface/macros.h"
#include "boccia_interfaces/msg/detail/score__functions.h"
#include "boccia_interfaces/msg/detail/score__struct.hpp"
#include "rosidl_typesupport_introspection_cpp/field_types.hpp"
#include "rosidl_typesupport_introspection_cpp/identifier.hpp"
#include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
#include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace boccia_interfaces
{

namespace msg
{

namespace rosidl_typesupport_introspection_cpp
{

void Score_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) boccia_interfaces::msg::Score(_init);
}

void Score_fini_function(void * message_memory)
{
  auto typed_message = static_cast<boccia_interfaces::msg::Score *>(message_memory);
  typed_message->~Score();
}

size_t size_function__Score__balls(const void * untyped_member)
{
  const auto * member = reinterpret_cast<const std::vector<boccia_interfaces::msg::Ball> *>(untyped_member);
  return member->size();
}

const void * get_const_function__Score__balls(const void * untyped_member, size_t index)
{
  const auto & member =
    *reinterpret_cast<const std::vector<boccia_interfaces::msg::Ball> *>(untyped_member);
  return &member[index];
}

void * get_function__Score__balls(void * untyped_member, size_t index)
{
  auto & member =
    *reinterpret_cast<std::vector<boccia_interfaces::msg::Ball> *>(untyped_member);
  return &member[index];
}

void fetch_function__Score__balls(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const auto & item = *reinterpret_cast<const boccia_interfaces::msg::Ball *>(
    get_const_function__Score__balls(untyped_member, index));
  auto & value = *reinterpret_cast<boccia_interfaces::msg::Ball *>(untyped_value);
  value = item;
}

void assign_function__Score__balls(
  void * untyped_member, size_t index, const void * untyped_value)
{
  auto & item = *reinterpret_cast<boccia_interfaces::msg::Ball *>(
    get_function__Score__balls(untyped_member, index));
  const auto & value = *reinterpret_cast<const boccia_interfaces::msg::Ball *>(untyped_value);
  item = value;
}

void resize_function__Score__balls(void * untyped_member, size_t size)
{
  auto * member =
    reinterpret_cast<std::vector<boccia_interfaces::msg::Ball> *>(untyped_member);
  member->resize(size);
}

size_t size_function__Score__distances(const void * untyped_member)
{
  const auto * member = reinterpret_cast<const std::vector<float> *>(untyped_member);
  return member->size();
}

const void * get_const_function__Score__distances(const void * untyped_member, size_t index)
{
  const auto & member =
    *reinterpret_cast<const std::vector<float> *>(untyped_member);
  return &member[index];
}

void * get_function__Score__distances(void * untyped_member, size_t index)
{
  auto & member =
    *reinterpret_cast<std::vector<float> *>(untyped_member);
  return &member[index];
}

void fetch_function__Score__distances(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const auto & item = *reinterpret_cast<const float *>(
    get_const_function__Score__distances(untyped_member, index));
  auto & value = *reinterpret_cast<float *>(untyped_value);
  value = item;
}

void assign_function__Score__distances(
  void * untyped_member, size_t index, const void * untyped_value)
{
  auto & item = *reinterpret_cast<float *>(
    get_function__Score__distances(untyped_member, index));
  const auto & value = *reinterpret_cast<const float *>(untyped_value);
  item = value;
}

void resize_function__Score__distances(void * untyped_member, size_t size)
{
  auto * member =
    reinterpret_cast<std::vector<float> *>(untyped_member);
  member->resize(size);
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember Score_message_member_array[6] = {
  {
    "header",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<std_msgs::msg::Header>(),  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces::msg::Score, header),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr,  // resize(index) function pointer
    false  // is_rosidl_buffer
  },
  {
    "jack_found",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces::msg::Score, jack_found),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr,  // resize(index) function pointer
    false  // is_rosidl_buffer
  },
  {
    "jack_position",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<geometry_msgs::msg::Point>(),  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces::msg::Score, jack_position),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr,  // resize(index) function pointer
    false  // is_rosidl_buffer
  },
  {
    "balls",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<boccia_interfaces::msg::Ball>(),  // members of sub message
    false,  // is key
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces::msg::Score, balls),  // bytes offset in struct
    nullptr,  // default value
    size_function__Score__balls,  // size() function pointer
    get_const_function__Score__balls,  // get_const(index) function pointer
    get_function__Score__balls,  // get(index) function pointer
    fetch_function__Score__balls,  // fetch(index, &value) function pointer
    assign_function__Score__balls,  // assign(index, value) function pointer
    resize_function__Score__balls,  // resize(index) function pointer
    false  // is_rosidl_buffer
  },
  {
    "distances",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is key
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces::msg::Score, distances),  // bytes offset in struct
    nullptr,  // default value
    size_function__Score__distances,  // size() function pointer
    get_const_function__Score__distances,  // get_const(index) function pointer
    get_function__Score__distances,  // get(index) function pointer
    fetch_function__Score__distances,  // fetch(index, &value) function pointer
    assign_function__Score__distances,  // assign(index, value) function pointer
    resize_function__Score__distances,  // resize(index) function pointer
    false  // is_rosidl_buffer
  },
  {
    "closest_type",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(boccia_interfaces::msg::Score, closest_type),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr,  // resize(index) function pointer
    false  // is_rosidl_buffer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers Score_message_members = {
  "boccia_interfaces::msg",  // message namespace
  "Score",  // message name
  6,  // number of fields
  sizeof(boccia_interfaces::msg::Score),
  false,  // has_any_key_member_
  Score_message_member_array,  // message members
  Score_init_function,  // function to initialize message memory (memory has to be allocated)
  Score_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t Score_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &Score_message_members,
  get_message_typesupport_handle_function,
  &boccia_interfaces__msg__Score__get_type_hash,
  &boccia_interfaces__msg__Score__get_type_description,
  &boccia_interfaces__msg__Score__get_type_description_sources,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace msg

}  // namespace boccia_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<boccia_interfaces::msg::Score>()
{
  return &::boccia_interfaces::msg::rosidl_typesupport_introspection_cpp::Score_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, msg, Score)() {
  return &::boccia_interfaces::msg::rosidl_typesupport_introspection_cpp::Score_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif
