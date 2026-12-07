// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from boccia_interfaces:action/ThrowBall.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/action/throw_ball.hpp"


#ifndef BOCCIA_INTERFACES__ACTION__DETAIL__THROW_BALL__TRAITS_HPP_
#define BOCCIA_INTERFACES__ACTION__DETAIL__THROW_BALL__TRAITS_HPP_

#include <stdint.h>

#include <array>
#include <cstddef>
#include <sstream>
#include <string>
#include <string_view>
#include <tuple>
#include <type_traits>
#include <utility>

#include "boccia_interfaces/action/detail/throw_ball__struct.hpp"
#include "rosidl_runtime_cpp/buffer__traits.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'ball'
// Member 'obstacles'
#include "boccia_interfaces/msg/detail/ball__traits.hpp"
// Member 'target'
#include "geometry_msgs/msg/detail/point__traits.hpp"

namespace boccia_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ThrowBall_Goal & msg,
  std::ostream & out)
{
  out << "{";
  // member: ball
  {
    out << "ball: ";
    to_flow_style_yaml(msg.ball, out);
    out << ", ";
  }

  // member: obstacles
  {
    if (msg.obstacles.size() == 0) {
      out << "obstacles: []";
    } else {
      out << "obstacles: [";
      size_t pending_items = msg.obstacles.size();
      for (auto item : msg.obstacles) {
        to_flow_style_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: style
  {
    out << "style: ";
    rosidl_generator_traits::value_to_yaml(msg.style, out);
    out << ", ";
  }

  // member: aim
  {
    out << "aim: ";
    rosidl_generator_traits::value_to_yaml(msg.aim, out);
    out << ", ";
  }

  // member: target
  {
    out << "target: ";
    to_flow_style_yaml(msg.target, out);
    out << ", ";
  }

  // member: direction
  {
    out << "direction: ";
    rosidl_generator_traits::value_to_yaml(msg.direction, out);
    out << ", ";
  }

  // member: swing_speed
  {
    out << "swing_speed: ";
    rosidl_generator_traits::value_to_yaml(msg.swing_speed, out);
    out << ", ";
  }

  // member: release_tilt
  {
    out << "release_tilt: ";
    rosidl_generator_traits::value_to_yaml(msg.release_tilt, out);
    out << ", ";
  }

  // member: release_lead
  {
    out << "release_lead: ";
    rosidl_generator_traits::value_to_yaml(msg.release_lead, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ThrowBall_Goal & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: ball
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "ball:\n";
    to_block_style_yaml(msg.ball, out, indentation + 2);
  }

  // member: obstacles
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.obstacles.size() == 0) {
      out << "obstacles: []\n";
    } else {
      out << "obstacles:\n";
      for (auto item : msg.obstacles) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "-\n";
        to_block_style_yaml(item, out, indentation + 2);
      }
    }
  }

  // member: style
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "style: ";
    rosidl_generator_traits::value_to_yaml(msg.style, out);
    out << "\n";
  }

  // member: aim
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "aim: ";
    rosidl_generator_traits::value_to_yaml(msg.aim, out);
    out << "\n";
  }

  // member: target
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "target:\n";
    to_block_style_yaml(msg.target, out, indentation + 2);
  }

  // member: direction
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "direction: ";
    rosidl_generator_traits::value_to_yaml(msg.direction, out);
    out << "\n";
  }

  // member: swing_speed
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "swing_speed: ";
    rosidl_generator_traits::value_to_yaml(msg.swing_speed, out);
    out << "\n";
  }

  // member: release_tilt
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "release_tilt: ";
    rosidl_generator_traits::value_to_yaml(msg.release_tilt, out);
    out << "\n";
  }

  // member: release_lead
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "release_lead: ";
    rosidl_generator_traits::value_to_yaml(msg.release_lead, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ThrowBall_Goal & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, boccia_interfaces::action::ThrowBall_Goal>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(
    std::forward<T>(msg).ball,
    std::forward<T>(msg).obstacles,
    std::forward<T>(msg).style,
    std::forward<T>(msg).aim,
    std::forward<T>(msg).target,
    std::forward<T>(msg).direction,
    std::forward<T>(msg).swing_speed,
    std::forward<T>(msg).release_tilt,
    std::forward<T>(msg).release_lead);
}

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall_Goal>()
{
  return "boccia_interfaces::action::ThrowBall_Goal";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall_Goal>()
{
  return "boccia_interfaces/action/ThrowBall_Goal";
}

template<>
struct has_fixed_size<boccia_interfaces::action::ThrowBall_Goal>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<boccia_interfaces::action::ThrowBall_Goal>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<boccia_interfaces::action::ThrowBall_Goal>
  : std::true_type {};

template<>
struct MessageTraits<boccia_interfaces::action::ThrowBall_Goal>
{
  static constexpr std::size_t member_count = 9;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "ball",
    "obstacles",
    "style",
    "aim",
    "target",
    "direction",
    "swing_speed",
    "release_tilt",
    "release_lead",
  };
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'predicted_landing'
// already included above
// #include "geometry_msgs/msg/detail/point__traits.hpp"

namespace boccia_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ThrowBall_Result & msg,
  std::ostream & out)
{
  out << "{";
  // member: success
  {
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << ", ";
  }

  // member: message
  {
    out << "message: ";
    rosidl_generator_traits::value_to_yaml(msg.message, out);
    out << ", ";
  }

  // member: actual_release_tilt
  {
    out << "actual_release_tilt: ";
    rosidl_generator_traits::value_to_yaml(msg.actual_release_tilt, out);
    out << ", ";
  }

  // member: predicted_landing
  {
    out << "predicted_landing: ";
    to_flow_style_yaml(msg.predicted_landing, out);
    out << ", ";
  }

  // member: style
  {
    out << "style: ";
    rosidl_generator_traits::value_to_yaml(msg.style, out);
    out << ", ";
  }

  // member: direction
  {
    out << "direction: ";
    rosidl_generator_traits::value_to_yaml(msg.direction, out);
    out << ", ";
  }

  // member: swing_speed
  {
    out << "swing_speed: ";
    rosidl_generator_traits::value_to_yaml(msg.swing_speed, out);
    out << ", ";
  }

  // member: release_tilt
  {
    out << "release_tilt: ";
    rosidl_generator_traits::value_to_yaml(msg.release_tilt, out);
    out << ", ";
  }

  // member: expected_spread
  {
    out << "expected_spread: ";
    rosidl_generator_traits::value_to_yaml(msg.expected_spread, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ThrowBall_Result & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: success
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << "\n";
  }

  // member: message
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "message: ";
    rosidl_generator_traits::value_to_yaml(msg.message, out);
    out << "\n";
  }

  // member: actual_release_tilt
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "actual_release_tilt: ";
    rosidl_generator_traits::value_to_yaml(msg.actual_release_tilt, out);
    out << "\n";
  }

  // member: predicted_landing
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "predicted_landing:\n";
    to_block_style_yaml(msg.predicted_landing, out, indentation + 2);
  }

  // member: style
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "style: ";
    rosidl_generator_traits::value_to_yaml(msg.style, out);
    out << "\n";
  }

  // member: direction
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "direction: ";
    rosidl_generator_traits::value_to_yaml(msg.direction, out);
    out << "\n";
  }

  // member: swing_speed
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "swing_speed: ";
    rosidl_generator_traits::value_to_yaml(msg.swing_speed, out);
    out << "\n";
  }

  // member: release_tilt
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "release_tilt: ";
    rosidl_generator_traits::value_to_yaml(msg.release_tilt, out);
    out << "\n";
  }

  // member: expected_spread
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "expected_spread: ";
    rosidl_generator_traits::value_to_yaml(msg.expected_spread, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ThrowBall_Result & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, boccia_interfaces::action::ThrowBall_Result>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(
    std::forward<T>(msg).success,
    std::forward<T>(msg).message,
    std::forward<T>(msg).actual_release_tilt,
    std::forward<T>(msg).predicted_landing,
    std::forward<T>(msg).style,
    std::forward<T>(msg).direction,
    std::forward<T>(msg).swing_speed,
    std::forward<T>(msg).release_tilt,
    std::forward<T>(msg).expected_spread);
}

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall_Result>()
{
  return "boccia_interfaces::action::ThrowBall_Result";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall_Result>()
{
  return "boccia_interfaces/action/ThrowBall_Result";
}

template<>
struct has_fixed_size<boccia_interfaces::action::ThrowBall_Result>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<boccia_interfaces::action::ThrowBall_Result>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<boccia_interfaces::action::ThrowBall_Result>
  : std::true_type {};

template<>
struct MessageTraits<boccia_interfaces::action::ThrowBall_Result>
{
  static constexpr std::size_t member_count = 9;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "success",
    "message",
    "actual_release_tilt",
    "predicted_landing",
    "style",
    "direction",
    "swing_speed",
    "release_tilt",
    "expected_spread",
  };
};

}  // namespace rosidl_generator_traits

namespace boccia_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ThrowBall_Feedback & msg,
  std::ostream & out)
{
  out << "{";
  // member: stage
  {
    out << "stage: ";
    rosidl_generator_traits::value_to_yaml(msg.stage, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ThrowBall_Feedback & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: stage
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "stage: ";
    rosidl_generator_traits::value_to_yaml(msg.stage, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ThrowBall_Feedback & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, boccia_interfaces::action::ThrowBall_Feedback>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(std::forward<T>(msg).stage);
}

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall_Feedback>()
{
  return "boccia_interfaces::action::ThrowBall_Feedback";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall_Feedback>()
{
  return "boccia_interfaces/action/ThrowBall_Feedback";
}

template<>
struct has_fixed_size<boccia_interfaces::action::ThrowBall_Feedback>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<boccia_interfaces::action::ThrowBall_Feedback>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<boccia_interfaces::action::ThrowBall_Feedback>
  : std::true_type {};

template<>
struct MessageTraits<boccia_interfaces::action::ThrowBall_Feedback>
{
  static constexpr std::size_t member_count = 1;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "stage",
  };
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__traits.hpp"
// Member 'goal'
#include "boccia_interfaces/action/detail/throw_ball__traits.hpp"

namespace boccia_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ThrowBall_SendGoal_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: goal_id
  {
    out << "goal_id: ";
    to_flow_style_yaml(msg.goal_id, out);
    out << ", ";
  }

  // member: goal
  {
    out << "goal: ";
    to_flow_style_yaml(msg.goal, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ThrowBall_SendGoal_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: goal_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal_id:\n";
    to_block_style_yaml(msg.goal_id, out, indentation + 2);
  }

  // member: goal
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal:\n";
    to_block_style_yaml(msg.goal, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ThrowBall_SendGoal_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, boccia_interfaces::action::ThrowBall_SendGoal_Request>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(
    std::forward<T>(msg).goal_id,
    std::forward<T>(msg).goal);
}

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall_SendGoal_Request>()
{
  return "boccia_interfaces::action::ThrowBall_SendGoal_Request";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall_SendGoal_Request>()
{
  return "boccia_interfaces/action/ThrowBall_SendGoal_Request";
}

template<>
struct has_fixed_size<boccia_interfaces::action::ThrowBall_SendGoal_Request>
  : std::integral_constant<bool, has_fixed_size<boccia_interfaces::action::ThrowBall_Goal>::value && has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<boccia_interfaces::action::ThrowBall_SendGoal_Request>
  : std::integral_constant<bool, has_bounded_size<boccia_interfaces::action::ThrowBall_Goal>::value && has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<boccia_interfaces::action::ThrowBall_SendGoal_Request>
  : std::true_type {};

template<>
struct MessageTraits<boccia_interfaces::action::ThrowBall_SendGoal_Request>
{
  static constexpr std::size_t member_count = 2;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "goal_id",
    "goal",
  };
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__traits.hpp"

namespace boccia_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ThrowBall_SendGoal_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: accepted
  {
    out << "accepted: ";
    rosidl_generator_traits::value_to_yaml(msg.accepted, out);
    out << ", ";
  }

  // member: stamp
  {
    out << "stamp: ";
    to_flow_style_yaml(msg.stamp, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ThrowBall_SendGoal_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: accepted
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "accepted: ";
    rosidl_generator_traits::value_to_yaml(msg.accepted, out);
    out << "\n";
  }

  // member: stamp
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "stamp:\n";
    to_block_style_yaml(msg.stamp, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ThrowBall_SendGoal_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, boccia_interfaces::action::ThrowBall_SendGoal_Response>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(
    std::forward<T>(msg).accepted,
    std::forward<T>(msg).stamp);
}

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall_SendGoal_Response>()
{
  return "boccia_interfaces::action::ThrowBall_SendGoal_Response";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall_SendGoal_Response>()
{
  return "boccia_interfaces/action/ThrowBall_SendGoal_Response";
}

template<>
struct has_fixed_size<boccia_interfaces::action::ThrowBall_SendGoal_Response>
  : std::integral_constant<bool, has_fixed_size<builtin_interfaces::msg::Time>::value> {};

template<>
struct has_bounded_size<boccia_interfaces::action::ThrowBall_SendGoal_Response>
  : std::integral_constant<bool, has_bounded_size<builtin_interfaces::msg::Time>::value> {};

template<>
struct is_message<boccia_interfaces::action::ThrowBall_SendGoal_Response>
  : std::true_type {};

template<>
struct MessageTraits<boccia_interfaces::action::ThrowBall_SendGoal_Response>
{
  static constexpr std::size_t member_count = 2;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "accepted",
    "stamp",
  };
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'info'
#include "service_msgs/msg/detail/service_event_info__traits.hpp"

namespace boccia_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ThrowBall_SendGoal_Event & msg,
  std::ostream & out)
{
  out << "{";
  // member: info
  {
    out << "info: ";
    to_flow_style_yaml(msg.info, out);
    out << ", ";
  }

  // member: request
  {
    if (msg.request.size() == 0) {
      out << "request: []";
    } else {
      out << "request: [";
      size_t pending_items = msg.request.size();
      for (auto item : msg.request) {
        to_flow_style_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: response
  {
    if (msg.response.size() == 0) {
      out << "response: []";
    } else {
      out << "response: [";
      size_t pending_items = msg.response.size();
      for (auto item : msg.response) {
        to_flow_style_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ThrowBall_SendGoal_Event & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: info
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "info:\n";
    to_block_style_yaml(msg.info, out, indentation + 2);
  }

  // member: request
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.request.size() == 0) {
      out << "request: []\n";
    } else {
      out << "request:\n";
      for (auto item : msg.request) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "-\n";
        to_block_style_yaml(item, out, indentation + 2);
      }
    }
  }

  // member: response
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.response.size() == 0) {
      out << "response: []\n";
    } else {
      out << "response:\n";
      for (auto item : msg.response) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "-\n";
        to_block_style_yaml(item, out, indentation + 2);
      }
    }
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ThrowBall_SendGoal_Event & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, boccia_interfaces::action::ThrowBall_SendGoal_Event>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(
    std::forward<T>(msg).info,
    std::forward<T>(msg).request,
    std::forward<T>(msg).response);
}

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall_SendGoal_Event>()
{
  return "boccia_interfaces::action::ThrowBall_SendGoal_Event";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall_SendGoal_Event>()
{
  return "boccia_interfaces/action/ThrowBall_SendGoal_Event";
}

template<>
struct has_fixed_size<boccia_interfaces::action::ThrowBall_SendGoal_Event>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<boccia_interfaces::action::ThrowBall_SendGoal_Event>
  : std::integral_constant<bool, has_bounded_size<boccia_interfaces::action::ThrowBall_SendGoal_Request>::value && has_bounded_size<boccia_interfaces::action::ThrowBall_SendGoal_Response>::value && has_bounded_size<service_msgs::msg::ServiceEventInfo>::value> {};

template<>
struct is_message<boccia_interfaces::action::ThrowBall_SendGoal_Event>
  : std::true_type {};

template<>
struct MessageTraits<boccia_interfaces::action::ThrowBall_SendGoal_Event>
{
  static constexpr std::size_t member_count = 3;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "info",
    "request",
    "response",
  };
};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall_SendGoal>()
{
  return "boccia_interfaces::action::ThrowBall_SendGoal";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall_SendGoal>()
{
  return "boccia_interfaces/action/ThrowBall_SendGoal";
}

template<>
struct has_fixed_size<boccia_interfaces::action::ThrowBall_SendGoal>
  : std::integral_constant<
    bool,
    has_fixed_size<boccia_interfaces::action::ThrowBall_SendGoal_Request>::value &&
    has_fixed_size<boccia_interfaces::action::ThrowBall_SendGoal_Response>::value
  >
{
};

template<>
struct has_bounded_size<boccia_interfaces::action::ThrowBall_SendGoal>
  : std::integral_constant<
    bool,
    has_bounded_size<boccia_interfaces::action::ThrowBall_SendGoal_Request>::value &&
    has_bounded_size<boccia_interfaces::action::ThrowBall_SendGoal_Response>::value
  >
{
};

template<>
struct is_service<boccia_interfaces::action::ThrowBall_SendGoal>
  : std::true_type
{
};

template<>
struct is_service_request<boccia_interfaces::action::ThrowBall_SendGoal_Request>
  : std::true_type
{
};

template<>
struct is_service_response<boccia_interfaces::action::ThrowBall_SendGoal_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__traits.hpp"

namespace boccia_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ThrowBall_GetResult_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: goal_id
  {
    out << "goal_id: ";
    to_flow_style_yaml(msg.goal_id, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ThrowBall_GetResult_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: goal_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal_id:\n";
    to_block_style_yaml(msg.goal_id, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ThrowBall_GetResult_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, boccia_interfaces::action::ThrowBall_GetResult_Request>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(std::forward<T>(msg).goal_id);
}

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall_GetResult_Request>()
{
  return "boccia_interfaces::action::ThrowBall_GetResult_Request";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall_GetResult_Request>()
{
  return "boccia_interfaces/action/ThrowBall_GetResult_Request";
}

template<>
struct has_fixed_size<boccia_interfaces::action::ThrowBall_GetResult_Request>
  : std::integral_constant<bool, has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<boccia_interfaces::action::ThrowBall_GetResult_Request>
  : std::integral_constant<bool, has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<boccia_interfaces::action::ThrowBall_GetResult_Request>
  : std::true_type {};

template<>
struct MessageTraits<boccia_interfaces::action::ThrowBall_GetResult_Request>
{
  static constexpr std::size_t member_count = 1;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "goal_id",
  };
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'result'
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__traits.hpp"

namespace boccia_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ThrowBall_GetResult_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: status
  {
    out << "status: ";
    rosidl_generator_traits::value_to_yaml(msg.status, out);
    out << ", ";
  }

  // member: result
  {
    out << "result: ";
    to_flow_style_yaml(msg.result, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ThrowBall_GetResult_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: status
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "status: ";
    rosidl_generator_traits::value_to_yaml(msg.status, out);
    out << "\n";
  }

  // member: result
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "result:\n";
    to_block_style_yaml(msg.result, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ThrowBall_GetResult_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, boccia_interfaces::action::ThrowBall_GetResult_Response>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(
    std::forward<T>(msg).status,
    std::forward<T>(msg).result);
}

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall_GetResult_Response>()
{
  return "boccia_interfaces::action::ThrowBall_GetResult_Response";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall_GetResult_Response>()
{
  return "boccia_interfaces/action/ThrowBall_GetResult_Response";
}

template<>
struct has_fixed_size<boccia_interfaces::action::ThrowBall_GetResult_Response>
  : std::integral_constant<bool, has_fixed_size<boccia_interfaces::action::ThrowBall_Result>::value> {};

template<>
struct has_bounded_size<boccia_interfaces::action::ThrowBall_GetResult_Response>
  : std::integral_constant<bool, has_bounded_size<boccia_interfaces::action::ThrowBall_Result>::value> {};

template<>
struct is_message<boccia_interfaces::action::ThrowBall_GetResult_Response>
  : std::true_type {};

template<>
struct MessageTraits<boccia_interfaces::action::ThrowBall_GetResult_Response>
{
  static constexpr std::size_t member_count = 2;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "status",
    "result",
  };
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'info'
// already included above
// #include "service_msgs/msg/detail/service_event_info__traits.hpp"

namespace boccia_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ThrowBall_GetResult_Event & msg,
  std::ostream & out)
{
  out << "{";
  // member: info
  {
    out << "info: ";
    to_flow_style_yaml(msg.info, out);
    out << ", ";
  }

  // member: request
  {
    if (msg.request.size() == 0) {
      out << "request: []";
    } else {
      out << "request: [";
      size_t pending_items = msg.request.size();
      for (auto item : msg.request) {
        to_flow_style_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: response
  {
    if (msg.response.size() == 0) {
      out << "response: []";
    } else {
      out << "response: [";
      size_t pending_items = msg.response.size();
      for (auto item : msg.response) {
        to_flow_style_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ThrowBall_GetResult_Event & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: info
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "info:\n";
    to_block_style_yaml(msg.info, out, indentation + 2);
  }

  // member: request
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.request.size() == 0) {
      out << "request: []\n";
    } else {
      out << "request:\n";
      for (auto item : msg.request) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "-\n";
        to_block_style_yaml(item, out, indentation + 2);
      }
    }
  }

  // member: response
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.response.size() == 0) {
      out << "response: []\n";
    } else {
      out << "response:\n";
      for (auto item : msg.response) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "-\n";
        to_block_style_yaml(item, out, indentation + 2);
      }
    }
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ThrowBall_GetResult_Event & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, boccia_interfaces::action::ThrowBall_GetResult_Event>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(
    std::forward<T>(msg).info,
    std::forward<T>(msg).request,
    std::forward<T>(msg).response);
}

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall_GetResult_Event>()
{
  return "boccia_interfaces::action::ThrowBall_GetResult_Event";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall_GetResult_Event>()
{
  return "boccia_interfaces/action/ThrowBall_GetResult_Event";
}

template<>
struct has_fixed_size<boccia_interfaces::action::ThrowBall_GetResult_Event>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<boccia_interfaces::action::ThrowBall_GetResult_Event>
  : std::integral_constant<bool, has_bounded_size<boccia_interfaces::action::ThrowBall_GetResult_Request>::value && has_bounded_size<boccia_interfaces::action::ThrowBall_GetResult_Response>::value && has_bounded_size<service_msgs::msg::ServiceEventInfo>::value> {};

template<>
struct is_message<boccia_interfaces::action::ThrowBall_GetResult_Event>
  : std::true_type {};

template<>
struct MessageTraits<boccia_interfaces::action::ThrowBall_GetResult_Event>
{
  static constexpr std::size_t member_count = 3;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "info",
    "request",
    "response",
  };
};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall_GetResult>()
{
  return "boccia_interfaces::action::ThrowBall_GetResult";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall_GetResult>()
{
  return "boccia_interfaces/action/ThrowBall_GetResult";
}

template<>
struct has_fixed_size<boccia_interfaces::action::ThrowBall_GetResult>
  : std::integral_constant<
    bool,
    has_fixed_size<boccia_interfaces::action::ThrowBall_GetResult_Request>::value &&
    has_fixed_size<boccia_interfaces::action::ThrowBall_GetResult_Response>::value
  >
{
};

template<>
struct has_bounded_size<boccia_interfaces::action::ThrowBall_GetResult>
  : std::integral_constant<
    bool,
    has_bounded_size<boccia_interfaces::action::ThrowBall_GetResult_Request>::value &&
    has_bounded_size<boccia_interfaces::action::ThrowBall_GetResult_Response>::value
  >
{
};

template<>
struct is_service<boccia_interfaces::action::ThrowBall_GetResult>
  : std::true_type
{
};

template<>
struct is_service_request<boccia_interfaces::action::ThrowBall_GetResult_Request>
  : std::true_type
{
};

template<>
struct is_service_response<boccia_interfaces::action::ThrowBall_GetResult_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__traits.hpp"
// Member 'feedback'
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__traits.hpp"

namespace boccia_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ThrowBall_FeedbackMessage & msg,
  std::ostream & out)
{
  out << "{";
  // member: goal_id
  {
    out << "goal_id: ";
    to_flow_style_yaml(msg.goal_id, out);
    out << ", ";
  }

  // member: feedback
  {
    out << "feedback: ";
    to_flow_style_yaml(msg.feedback, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ThrowBall_FeedbackMessage & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: goal_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal_id:\n";
    to_block_style_yaml(msg.goal_id, out, indentation + 2);
  }

  // member: feedback
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "feedback:\n";
    to_block_style_yaml(msg.feedback, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ThrowBall_FeedbackMessage & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, boccia_interfaces::action::ThrowBall_FeedbackMessage>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(
    std::forward<T>(msg).goal_id,
    std::forward<T>(msg).feedback);
}

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall_FeedbackMessage>()
{
  return "boccia_interfaces::action::ThrowBall_FeedbackMessage";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall_FeedbackMessage>()
{
  return "boccia_interfaces/action/ThrowBall_FeedbackMessage";
}

template<>
struct has_fixed_size<boccia_interfaces::action::ThrowBall_FeedbackMessage>
  : std::integral_constant<bool, has_fixed_size<boccia_interfaces::action::ThrowBall_Feedback>::value && has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<boccia_interfaces::action::ThrowBall_FeedbackMessage>
  : std::integral_constant<bool, has_bounded_size<boccia_interfaces::action::ThrowBall_Feedback>::value && has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<boccia_interfaces::action::ThrowBall_FeedbackMessage>
  : std::true_type {};

template<>
struct MessageTraits<boccia_interfaces::action::ThrowBall_FeedbackMessage>
{
  static constexpr std::size_t member_count = 2;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "goal_id",
    "feedback",
  };
};

}  // namespace rosidl_generator_traits


namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<boccia_interfaces::action::ThrowBall>()
{
  return "boccia_interfaces::action::ThrowBall";
}

template<>
constexpr const char * name<boccia_interfaces::action::ThrowBall>()
{
  return "boccia_interfaces/action/ThrowBall";
}

template<>
struct is_action<boccia_interfaces::action::ThrowBall>
  : std::true_type
{
};

template<>
struct is_action_goal<boccia_interfaces::action::ThrowBall_Goal>
  : std::true_type
{
};

template<>
struct is_action_result<boccia_interfaces::action::ThrowBall_Result>
  : std::true_type
{
};

template<>
struct is_action_feedback<boccia_interfaces::action::ThrowBall_Feedback>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits


#endif  // BOCCIA_INTERFACES__ACTION__DETAIL__THROW_BALL__TRAITS_HPP_
