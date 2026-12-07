// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from boccia_interfaces:msg/Ball.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/msg/ball.hpp"


#ifndef BOCCIA_INTERFACES__MSG__DETAIL__BALL__BUILDER_HPP_
#define BOCCIA_INTERFACES__MSG__DETAIL__BALL__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "boccia_interfaces/msg/detail/ball__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace boccia_interfaces
{

namespace msg
{

namespace builder
{

class Init_Ball_confidence
{
public:
  explicit Init_Ball_confidence(::boccia_interfaces::msg::Ball & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::msg::Ball confidence(::boccia_interfaces::msg::Ball::_confidence_type arg)
  {
    msg_.confidence = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::msg::Ball msg_;
};

class Init_Ball_diameter
{
public:
  explicit Init_Ball_diameter(::boccia_interfaces::msg::Ball & msg)
  : msg_(msg)
  {}
  Init_Ball_confidence diameter(::boccia_interfaces::msg::Ball::_diameter_type arg)
  {
    msg_.diameter = std::move(arg);
    return Init_Ball_confidence(msg_);
  }

private:
  ::boccia_interfaces::msg::Ball msg_;
};

class Init_Ball_position
{
public:
  explicit Init_Ball_position(::boccia_interfaces::msg::Ball & msg)
  : msg_(msg)
  {}
  Init_Ball_diameter position(::boccia_interfaces::msg::Ball::_position_type arg)
  {
    msg_.position = std::move(arg);
    return Init_Ball_diameter(msg_);
  }

private:
  ::boccia_interfaces::msg::Ball msg_;
};

class Init_Ball_id
{
public:
  explicit Init_Ball_id(::boccia_interfaces::msg::Ball & msg)
  : msg_(msg)
  {}
  Init_Ball_position id(::boccia_interfaces::msg::Ball::_id_type arg)
  {
    msg_.id = std::move(arg);
    return Init_Ball_position(msg_);
  }

private:
  ::boccia_interfaces::msg::Ball msg_;
};

class Init_Ball_type
{
public:
  Init_Ball_type()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_Ball_id type(::boccia_interfaces::msg::Ball::_type_type arg)
  {
    msg_.type = std::move(arg);
    return Init_Ball_id(msg_);
  }

private:
  ::boccia_interfaces::msg::Ball msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::msg::Ball>()
{
  return boccia_interfaces::msg::builder::Init_Ball_type();
}

}  // namespace boccia_interfaces

#endif  // BOCCIA_INTERFACES__MSG__DETAIL__BALL__BUILDER_HPP_
