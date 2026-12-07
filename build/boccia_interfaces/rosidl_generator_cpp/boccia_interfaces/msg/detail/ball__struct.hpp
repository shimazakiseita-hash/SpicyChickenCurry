// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from boccia_interfaces:msg/Ball.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/msg/ball.hpp"


#ifndef BOCCIA_INTERFACES__MSG__DETAIL__BALL__STRUCT_HPP_
#define BOCCIA_INTERFACES__MSG__DETAIL__BALL__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_buffer/buffer.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'position'
#include "geometry_msgs/msg/detail/point__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__boccia_interfaces__msg__Ball __attribute__((deprecated))
#else
# define DEPRECATED__boccia_interfaces__msg__Ball __declspec(deprecated)
#endif

namespace boccia_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct Ball_
{
  using Type = Ball_<ContainerAllocator>;

  explicit Ball_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : position(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->type = 0;
      this->id = 0ul;
      this->diameter = 0.0f;
      this->confidence = 0.0f;
    }
  }

  explicit Ball_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : position(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->type = 0;
      this->id = 0ul;
      this->diameter = 0.0f;
      this->confidence = 0.0f;
    }
  }

  // field types and members
  using _type_type =
    uint8_t;
  _type_type type;
  using _id_type =
    uint32_t;
  _id_type id;
  using _position_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _position_type position;
  using _diameter_type =
    float;
  _diameter_type diameter;
  using _confidence_type =
    float;
  _confidence_type confidence;

  // setters for named parameter idiom
  Type & set__type(
    const uint8_t & _arg)
  {
    this->type = _arg;
    return *this;
  }
  Type & set__id(
    const uint32_t & _arg)
  {
    this->id = _arg;
    return *this;
  }
  Type & set__position(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->position = _arg;
    return *this;
  }
  Type & set__diameter(
    const float & _arg)
  {
    this->diameter = _arg;
    return *this;
  }
  Type & set__confidence(
    const float & _arg)
  {
    this->confidence = _arg;
    return *this;
  }

  // constant declarations
  static constexpr uint8_t TYPE_UNKNOWN =
    0u;
  static constexpr uint8_t TYPE_JACK =
    1u;
  static constexpr uint8_t TYPE_RED =
    2u;
  static constexpr uint8_t TYPE_BLUE =
    3u;

  // pointer types
  using RawPtr =
    boccia_interfaces::msg::Ball_<ContainerAllocator> *;
  using ConstRawPtr =
    const boccia_interfaces::msg::Ball_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<boccia_interfaces::msg::Ball_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<boccia_interfaces::msg::Ball_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::msg::Ball_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::msg::Ball_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::msg::Ball_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::msg::Ball_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<boccia_interfaces::msg::Ball_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<boccia_interfaces::msg::Ball_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__boccia_interfaces__msg__Ball
    std::shared_ptr<boccia_interfaces::msg::Ball_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__boccia_interfaces__msg__Ball
    std::shared_ptr<boccia_interfaces::msg::Ball_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const Ball_ & other) const
  {
    if (this->type != other.type) {
      return false;
    }
    if (this->id != other.id) {
      return false;
    }
    if (this->position != other.position) {
      return false;
    }
    if (this->diameter != other.diameter) {
      return false;
    }
    if (this->confidence != other.confidence) {
      return false;
    }
    return true;
  }
  bool operator!=(const Ball_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct Ball_

// alias to use template instance with default allocator
using Ball =
  boccia_interfaces::msg::Ball_<std::allocator<void>>;

// constant definitions
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t Ball_<ContainerAllocator>::TYPE_UNKNOWN;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t Ball_<ContainerAllocator>::TYPE_JACK;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t Ball_<ContainerAllocator>::TYPE_RED;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t Ball_<ContainerAllocator>::TYPE_BLUE;
#endif  // __cplusplus < 201703L

}  // namespace msg

}  // namespace boccia_interfaces

#endif  // BOCCIA_INTERFACES__MSG__DETAIL__BALL__STRUCT_HPP_
