// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from boccia_interfaces:msg/Score.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/msg/score.hpp"


#ifndef BOCCIA_INTERFACES__MSG__DETAIL__SCORE__STRUCT_HPP_
#define BOCCIA_INTERFACES__MSG__DETAIL__SCORE__STRUCT_HPP_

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
// Member 'header'
#include "std_msgs/msg/detail/header__struct.hpp"
// Member 'jack_position'
#include "geometry_msgs/msg/detail/point__struct.hpp"
// Member 'balls'
#include "boccia_interfaces/msg/detail/ball__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__boccia_interfaces__msg__Score __attribute__((deprecated))
#else
# define DEPRECATED__boccia_interfaces__msg__Score __declspec(deprecated)
#endif

namespace boccia_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct Score_
{
  using Type = Score_<ContainerAllocator>;

  explicit Score_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    jack_position(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->jack_found = false;
      this->closest_type = 0;
    }
  }

  explicit Score_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    jack_position(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->jack_found = false;
      this->closest_type = 0;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _jack_found_type =
    bool;
  _jack_found_type jack_found;
  using _jack_position_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _jack_position_type jack_position;
  using _balls_type =
    std::vector<boccia_interfaces::msg::Ball_<ContainerAllocator>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<boccia_interfaces::msg::Ball_<ContainerAllocator>>>;
  _balls_type balls;
  using _distances_type =
    std::vector<float, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<float>>;
  _distances_type distances;
  using _closest_type_type =
    uint8_t;
  _closest_type_type closest_type;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__jack_found(
    const bool & _arg)
  {
    this->jack_found = _arg;
    return *this;
  }
  Type & set__jack_position(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->jack_position = _arg;
    return *this;
  }
  Type & set__balls(
    const std::vector<boccia_interfaces::msg::Ball_<ContainerAllocator>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<boccia_interfaces::msg::Ball_<ContainerAllocator>>> & _arg)
  {
    this->balls = _arg;
    return *this;
  }
  Type & set__distances(
    const std::vector<float, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<float>> & _arg)
  {
    this->distances = _arg;
    return *this;
  }
  Type & set__closest_type(
    const uint8_t & _arg)
  {
    this->closest_type = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    boccia_interfaces::msg::Score_<ContainerAllocator> *;
  using ConstRawPtr =
    const boccia_interfaces::msg::Score_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<boccia_interfaces::msg::Score_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<boccia_interfaces::msg::Score_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::msg::Score_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::msg::Score_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::msg::Score_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::msg::Score_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<boccia_interfaces::msg::Score_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<boccia_interfaces::msg::Score_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__boccia_interfaces__msg__Score
    std::shared_ptr<boccia_interfaces::msg::Score_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__boccia_interfaces__msg__Score
    std::shared_ptr<boccia_interfaces::msg::Score_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const Score_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->jack_found != other.jack_found) {
      return false;
    }
    if (this->jack_position != other.jack_position) {
      return false;
    }
    if (this->balls != other.balls) {
      return false;
    }
    if (this->distances != other.distances) {
      return false;
    }
    if (this->closest_type != other.closest_type) {
      return false;
    }
    return true;
  }
  bool operator!=(const Score_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct Score_

// alias to use template instance with default allocator
using Score =
  boccia_interfaces::msg::Score_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace boccia_interfaces

#endif  // BOCCIA_INTERFACES__MSG__DETAIL__SCORE__STRUCT_HPP_
