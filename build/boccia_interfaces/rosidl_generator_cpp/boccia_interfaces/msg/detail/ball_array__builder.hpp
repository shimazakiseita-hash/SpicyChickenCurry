// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from boccia_interfaces:msg/BallArray.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/msg/ball_array.hpp"


#ifndef BOCCIA_INTERFACES__MSG__DETAIL__BALL_ARRAY__BUILDER_HPP_
#define BOCCIA_INTERFACES__MSG__DETAIL__BALL_ARRAY__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "boccia_interfaces/msg/detail/ball_array__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace boccia_interfaces
{

namespace msg
{

namespace builder
{

class Init_BallArray_balls
{
public:
  explicit Init_BallArray_balls(::boccia_interfaces::msg::BallArray & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::msg::BallArray balls(::boccia_interfaces::msg::BallArray::_balls_type arg)
  {
    msg_.balls = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::msg::BallArray msg_;
};

class Init_BallArray_header
{
public:
  Init_BallArray_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_BallArray_balls header(::boccia_interfaces::msg::BallArray::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_BallArray_balls(msg_);
  }

private:
  ::boccia_interfaces::msg::BallArray msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::msg::BallArray>()
{
  return boccia_interfaces::msg::builder::Init_BallArray_header();
}

}  // namespace boccia_interfaces

#endif  // BOCCIA_INTERFACES__MSG__DETAIL__BALL_ARRAY__BUILDER_HPP_
