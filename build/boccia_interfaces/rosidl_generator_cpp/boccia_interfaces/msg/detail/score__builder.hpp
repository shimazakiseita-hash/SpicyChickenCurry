// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from boccia_interfaces:msg/Score.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/msg/score.hpp"


#ifndef BOCCIA_INTERFACES__MSG__DETAIL__SCORE__BUILDER_HPP_
#define BOCCIA_INTERFACES__MSG__DETAIL__SCORE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "boccia_interfaces/msg/detail/score__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace boccia_interfaces
{

namespace msg
{

namespace builder
{

class Init_Score_closest_type
{
public:
  explicit Init_Score_closest_type(::boccia_interfaces::msg::Score & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::msg::Score closest_type(::boccia_interfaces::msg::Score::_closest_type_type arg)
  {
    msg_.closest_type = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::msg::Score msg_;
};

class Init_Score_distances
{
public:
  explicit Init_Score_distances(::boccia_interfaces::msg::Score & msg)
  : msg_(msg)
  {}
  Init_Score_closest_type distances(::boccia_interfaces::msg::Score::_distances_type arg)
  {
    msg_.distances = std::move(arg);
    return Init_Score_closest_type(msg_);
  }

private:
  ::boccia_interfaces::msg::Score msg_;
};

class Init_Score_balls
{
public:
  explicit Init_Score_balls(::boccia_interfaces::msg::Score & msg)
  : msg_(msg)
  {}
  Init_Score_distances balls(::boccia_interfaces::msg::Score::_balls_type arg)
  {
    msg_.balls = std::move(arg);
    return Init_Score_distances(msg_);
  }

private:
  ::boccia_interfaces::msg::Score msg_;
};

class Init_Score_jack_position
{
public:
  explicit Init_Score_jack_position(::boccia_interfaces::msg::Score & msg)
  : msg_(msg)
  {}
  Init_Score_balls jack_position(::boccia_interfaces::msg::Score::_jack_position_type arg)
  {
    msg_.jack_position = std::move(arg);
    return Init_Score_balls(msg_);
  }

private:
  ::boccia_interfaces::msg::Score msg_;
};

class Init_Score_jack_found
{
public:
  explicit Init_Score_jack_found(::boccia_interfaces::msg::Score & msg)
  : msg_(msg)
  {}
  Init_Score_jack_position jack_found(::boccia_interfaces::msg::Score::_jack_found_type arg)
  {
    msg_.jack_found = std::move(arg);
    return Init_Score_jack_position(msg_);
  }

private:
  ::boccia_interfaces::msg::Score msg_;
};

class Init_Score_header
{
public:
  Init_Score_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_Score_jack_found header(::boccia_interfaces::msg::Score::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_Score_jack_found(msg_);
  }

private:
  ::boccia_interfaces::msg::Score msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::msg::Score>()
{
  return boccia_interfaces::msg::builder::Init_Score_header();
}

}  // namespace boccia_interfaces

#endif  // BOCCIA_INTERFACES__MSG__DETAIL__SCORE__BUILDER_HPP_
