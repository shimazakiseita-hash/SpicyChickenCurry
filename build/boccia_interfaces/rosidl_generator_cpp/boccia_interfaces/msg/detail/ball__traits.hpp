// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from boccia_interfaces:msg/Ball.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/msg/ball.hpp"


#ifndef BOCCIA_INTERFACES__MSG__DETAIL__BALL__TRAITS_HPP_
#define BOCCIA_INTERFACES__MSG__DETAIL__BALL__TRAITS_HPP_

#include <stdint.h>

#include <array>
#include <cstddef>
#include <sstream>
#include <string>
#include <string_view>
#include <tuple>
#include <type_traits>
#include <utility>

#include "boccia_interfaces/msg/detail/ball__struct.hpp"
#include "rosidl_runtime_cpp/buffer__traits.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'position'
#include "geometry_msgs/msg/detail/point__traits.hpp"

namespace boccia_interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const Ball & msg,
  std::ostream & out)
{
  out << "{";
  // member: type
  {
    out << "type: ";
    rosidl_generator_traits::value_to_yaml(msg.type, out);
    out << ", ";
  }

  // member: id
  {
    out << "id: ";
    rosidl_generator_traits::value_to_yaml(msg.id, out);
    out << ", ";
  }

  // member: position
  {
    out << "position: ";
    to_flow_style_yaml(msg.position, out);
    out << ", ";
  }

  // member: diameter
  {
    out << "diameter: ";
    rosidl_generator_traits::value_to_yaml(msg.diameter, out);
    out << ", ";
  }

  // member: confidence
  {
    out << "confidence: ";
    rosidl_generator_traits::value_to_yaml(msg.confidence, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Ball & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: type
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "type: ";
    rosidl_generator_traits::value_to_yaml(msg.type, out);
    out << "\n";
  }

  // member: id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "id: ";
    rosidl_generator_traits::value_to_yaml(msg.id, out);
    out << "\n";
  }

  // member: position
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position:\n";
    to_block_style_yaml(msg.position, out, indentation + 2);
  }

  // member: diameter
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "diameter: ";
    rosidl_generator_traits::value_to_yaml(msg.diameter, out);
    out << "\n";
  }

  // member: confidence
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "confidence: ";
    rosidl_generator_traits::value_to_yaml(msg.confidence, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Ball & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, boccia_interfaces::msg::Ball>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(
    std::forward<T>(msg).type,
    std::forward<T>(msg).id,
    std::forward<T>(msg).position,
    std::forward<T>(msg).diameter,
    std::forward<T>(msg).confidence);
}

}  // namespace msg

}  // namespace boccia_interfaces

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::msg::Ball>()
{
  return "boccia_interfaces::msg::Ball";
}

template<>
constexpr const char * name<boccia_interfaces::msg::Ball>()
{
  return "boccia_interfaces/msg/Ball";
}

template<>
struct has_fixed_size<boccia_interfaces::msg::Ball>
  : std::integral_constant<bool, has_fixed_size<geometry_msgs::msg::Point>::value> {};

template<>
struct has_bounded_size<boccia_interfaces::msg::Ball>
  : std::integral_constant<bool, has_bounded_size<geometry_msgs::msg::Point>::value> {};

template<>
struct is_message<boccia_interfaces::msg::Ball>
  : std::true_type {};

template<>
struct MessageTraits<boccia_interfaces::msg::Ball>
{
  static constexpr std::size_t member_count = 5;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "type",
    "id",
    "position",
    "diameter",
    "confidence",
  };
};

}  // namespace rosidl_generator_traits

#endif  // BOCCIA_INTERFACES__MSG__DETAIL__BALL__TRAITS_HPP_
