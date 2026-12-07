// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from boccia_interfaces:msg/Score.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/msg/score.hpp"


#ifndef BOCCIA_INTERFACES__MSG__DETAIL__SCORE__TRAITS_HPP_
#define BOCCIA_INTERFACES__MSG__DETAIL__SCORE__TRAITS_HPP_

#include <stdint.h>

#include <array>
#include <cstddef>
#include <sstream>
#include <string>
#include <string_view>
#include <tuple>
#include <type_traits>
#include <utility>

#include "boccia_interfaces/msg/detail/score__struct.hpp"
#include "rosidl_runtime_cpp/buffer__traits.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"
// Member 'jack_position'
#include "geometry_msgs/msg/detail/point__traits.hpp"
// Member 'balls'
#include "boccia_interfaces/msg/detail/ball__traits.hpp"

namespace boccia_interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const Score & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: jack_found
  {
    out << "jack_found: ";
    rosidl_generator_traits::value_to_yaml(msg.jack_found, out);
    out << ", ";
  }

  // member: jack_position
  {
    out << "jack_position: ";
    to_flow_style_yaml(msg.jack_position, out);
    out << ", ";
  }

  // member: balls
  {
    if (msg.balls.size() == 0) {
      out << "balls: []";
    } else {
      out << "balls: [";
      size_t pending_items = msg.balls.size();
      for (auto item : msg.balls) {
        to_flow_style_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: distances
  {
    if (msg.distances.size() == 0) {
      out << "distances: []";
    } else {
      out << "distances: [";
      size_t pending_items = msg.distances.size();
      for (auto item : msg.distances) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: closest_type
  {
    out << "closest_type: ";
    rosidl_generator_traits::value_to_yaml(msg.closest_type, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Score & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: header
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "header:\n";
    to_block_style_yaml(msg.header, out, indentation + 2);
  }

  // member: jack_found
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "jack_found: ";
    rosidl_generator_traits::value_to_yaml(msg.jack_found, out);
    out << "\n";
  }

  // member: jack_position
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "jack_position:\n";
    to_block_style_yaml(msg.jack_position, out, indentation + 2);
  }

  // member: balls
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.balls.size() == 0) {
      out << "balls: []\n";
    } else {
      out << "balls:\n";
      for (auto item : msg.balls) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "-\n";
        to_block_style_yaml(item, out, indentation + 2);
      }
    }
  }

  // member: distances
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.distances.size() == 0) {
      out << "distances: []\n";
    } else {
      out << "distances:\n";
      for (auto item : msg.distances) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: closest_type
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "closest_type: ";
    rosidl_generator_traits::value_to_yaml(msg.closest_type, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Score & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, boccia_interfaces::msg::Score>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(
    std::forward<T>(msg).header,
    std::forward<T>(msg).jack_found,
    std::forward<T>(msg).jack_position,
    std::forward<T>(msg).balls,
    std::forward<T>(msg).distances,
    std::forward<T>(msg).closest_type);
}

}  // namespace msg

}  // namespace boccia_interfaces

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::msg::Score>()
{
  return "boccia_interfaces::msg::Score";
}

template<>
constexpr const char * name<boccia_interfaces::msg::Score>()
{
  return "boccia_interfaces/msg/Score";
}

template<>
struct has_fixed_size<boccia_interfaces::msg::Score>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<boccia_interfaces::msg::Score>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<boccia_interfaces::msg::Score>
  : std::true_type {};

template<>
struct MessageTraits<boccia_interfaces::msg::Score>
{
  static constexpr std::size_t member_count = 6;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "header",
    "jack_found",
    "jack_position",
    "balls",
    "distances",
    "closest_type",
  };
};

}  // namespace rosidl_generator_traits

#endif  // BOCCIA_INTERFACES__MSG__DETAIL__SCORE__TRAITS_HPP_
