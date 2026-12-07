// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from boccia_interfaces:action/MoveBall.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/action/move_ball.hpp"


#ifndef BOCCIA_INTERFACES__ACTION__DETAIL__MOVE_BALL__STRUCT_HPP_
#define BOCCIA_INTERFACES__ACTION__DETAIL__MOVE_BALL__STRUCT_HPP_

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
// Member 'ball'
// Member 'obstacles'
#include "boccia_interfaces/msg/detail/ball__struct.hpp"
// Member 'target'
#include "geometry_msgs/msg/detail/point__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__boccia_interfaces__action__MoveBall_Goal __attribute__((deprecated))
#else
# define DEPRECATED__boccia_interfaces__action__MoveBall_Goal __declspec(deprecated)
#endif

namespace boccia_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveBall_Goal_
{
  using Type = MoveBall_Goal_<ContainerAllocator>;

  explicit MoveBall_Goal_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : ball(_init),
    target(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->target_frame = "";
      this->mode = 0;
    }
  }

  explicit MoveBall_Goal_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : ball(_alloc, _init),
    target(_alloc, _init),
    target_frame(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->target_frame = "";
      this->mode = 0;
    }
  }

  // field types and members
  using _ball_type =
    boccia_interfaces::msg::Ball_<ContainerAllocator>;
  _ball_type ball;
  using _target_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _target_type target;
  using _target_frame_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _target_frame_type target_frame;
  using _mode_type =
    uint8_t;
  _mode_type mode;
  using _obstacles_type =
    std::vector<boccia_interfaces::msg::Ball_<ContainerAllocator>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<boccia_interfaces::msg::Ball_<ContainerAllocator>>>;
  _obstacles_type obstacles;

  // setters for named parameter idiom
  Type & set__ball(
    const boccia_interfaces::msg::Ball_<ContainerAllocator> & _arg)
  {
    this->ball = _arg;
    return *this;
  }
  Type & set__target(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->target = _arg;
    return *this;
  }
  Type & set__target_frame(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->target_frame = _arg;
    return *this;
  }
  Type & set__mode(
    const uint8_t & _arg)
  {
    this->mode = _arg;
    return *this;
  }
  Type & set__obstacles(
    const std::vector<boccia_interfaces::msg::Ball_<ContainerAllocator>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<boccia_interfaces::msg::Ball_<ContainerAllocator>>> & _arg)
  {
    this->obstacles = _arg;
    return *this;
  }

  // constant declarations
  static constexpr uint8_t MODE_PLACE =
    0u;
  static constexpr uint8_t MODE_PUSH =
    1u;

  // pointer types
  using RawPtr =
    boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator> *;
  using ConstRawPtr =
    const boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_Goal
    std::shared_ptr<boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_Goal
    std::shared_ptr<boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveBall_Goal_ & other) const
  {
    if (this->ball != other.ball) {
      return false;
    }
    if (this->target != other.target) {
      return false;
    }
    if (this->target_frame != other.target_frame) {
      return false;
    }
    if (this->mode != other.mode) {
      return false;
    }
    if (this->obstacles != other.obstacles) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveBall_Goal_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveBall_Goal_

// alias to use template instance with default allocator
using MoveBall_Goal =
  boccia_interfaces::action::MoveBall_Goal_<std::allocator<void>>;

// constant definitions
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t MoveBall_Goal_<ContainerAllocator>::MODE_PLACE;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t MoveBall_Goal_<ContainerAllocator>::MODE_PUSH;
#endif  // __cplusplus < 201703L

}  // namespace action

}  // namespace boccia_interfaces


#ifndef _WIN32
# define DEPRECATED__boccia_interfaces__action__MoveBall_Result __attribute__((deprecated))
#else
# define DEPRECATED__boccia_interfaces__action__MoveBall_Result __declspec(deprecated)
#endif

namespace boccia_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveBall_Result_
{
  using Type = MoveBall_Result_<ContainerAllocator>;

  explicit MoveBall_Result_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
    }
  }

  explicit MoveBall_Result_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : message(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
    }
  }

  // field types and members
  using _success_type =
    bool;
  _success_type success;
  using _message_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _message_type message;

  // setters for named parameter idiom
  Type & set__success(
    const bool & _arg)
  {
    this->success = _arg;
    return *this;
  }
  Type & set__message(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->message = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    boccia_interfaces::action::MoveBall_Result_<ContainerAllocator> *;
  using ConstRawPtr =
    const boccia_interfaces::action::MoveBall_Result_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_Result_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_Result_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_Result_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_Result_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_Result_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_Result_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_Result_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_Result_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_Result
    std::shared_ptr<boccia_interfaces::action::MoveBall_Result_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_Result
    std::shared_ptr<boccia_interfaces::action::MoveBall_Result_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveBall_Result_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    if (this->message != other.message) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveBall_Result_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveBall_Result_

// alias to use template instance with default allocator
using MoveBall_Result =
  boccia_interfaces::action::MoveBall_Result_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace boccia_interfaces


#ifndef _WIN32
# define DEPRECATED__boccia_interfaces__action__MoveBall_Feedback __attribute__((deprecated))
#else
# define DEPRECATED__boccia_interfaces__action__MoveBall_Feedback __declspec(deprecated)
#endif

namespace boccia_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveBall_Feedback_
{
  using Type = MoveBall_Feedback_<ContainerAllocator>;

  explicit MoveBall_Feedback_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->stage = "";
    }
  }

  explicit MoveBall_Feedback_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : stage(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->stage = "";
    }
  }

  // field types and members
  using _stage_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _stage_type stage;

  // setters for named parameter idiom
  Type & set__stage(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->stage = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator> *;
  using ConstRawPtr =
    const boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_Feedback
    std::shared_ptr<boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_Feedback
    std::shared_ptr<boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveBall_Feedback_ & other) const
  {
    if (this->stage != other.stage) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveBall_Feedback_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveBall_Feedback_

// alias to use template instance with default allocator
using MoveBall_Feedback =
  boccia_interfaces::action::MoveBall_Feedback_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace boccia_interfaces


// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.hpp"
// Member 'goal'
#include "boccia_interfaces/action/detail/move_ball__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__boccia_interfaces__action__MoveBall_SendGoal_Request __attribute__((deprecated))
#else
# define DEPRECATED__boccia_interfaces__action__MoveBall_SendGoal_Request __declspec(deprecated)
#endif

namespace boccia_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveBall_SendGoal_Request_
{
  using Type = MoveBall_SendGoal_Request_<ContainerAllocator>;

  explicit MoveBall_SendGoal_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_init),
    goal(_init)
  {
    (void)_init;
  }

  explicit MoveBall_SendGoal_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_alloc, _init),
    goal(_alloc, _init)
  {
    (void)_init;
  }

  // field types and members
  using _goal_id_type =
    unique_identifier_msgs::msg::UUID_<ContainerAllocator>;
  _goal_id_type goal_id;
  using _goal_type =
    boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator>;
  _goal_type goal;

  // setters for named parameter idiom
  Type & set__goal_id(
    const unique_identifier_msgs::msg::UUID_<ContainerAllocator> & _arg)
  {
    this->goal_id = _arg;
    return *this;
  }
  Type & set__goal(
    const boccia_interfaces::action::MoveBall_Goal_<ContainerAllocator> & _arg)
  {
    this->goal = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_SendGoal_Request
    std::shared_ptr<boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_SendGoal_Request
    std::shared_ptr<boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveBall_SendGoal_Request_ & other) const
  {
    if (this->goal_id != other.goal_id) {
      return false;
    }
    if (this->goal != other.goal) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveBall_SendGoal_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveBall_SendGoal_Request_

// alias to use template instance with default allocator
using MoveBall_SendGoal_Request =
  boccia_interfaces::action::MoveBall_SendGoal_Request_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace boccia_interfaces


// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__boccia_interfaces__action__MoveBall_SendGoal_Response __attribute__((deprecated))
#else
# define DEPRECATED__boccia_interfaces__action__MoveBall_SendGoal_Response __declspec(deprecated)
#endif

namespace boccia_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveBall_SendGoal_Response_
{
  using Type = MoveBall_SendGoal_Response_<ContainerAllocator>;

  explicit MoveBall_SendGoal_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : stamp(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->accepted = false;
    }
  }

  explicit MoveBall_SendGoal_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : stamp(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->accepted = false;
    }
  }

  // field types and members
  using _accepted_type =
    bool;
  _accepted_type accepted;
  using _stamp_type =
    builtin_interfaces::msg::Time_<ContainerAllocator>;
  _stamp_type stamp;

  // setters for named parameter idiom
  Type & set__accepted(
    const bool & _arg)
  {
    this->accepted = _arg;
    return *this;
  }
  Type & set__stamp(
    const builtin_interfaces::msg::Time_<ContainerAllocator> & _arg)
  {
    this->stamp = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_SendGoal_Response
    std::shared_ptr<boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_SendGoal_Response
    std::shared_ptr<boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveBall_SendGoal_Response_ & other) const
  {
    if (this->accepted != other.accepted) {
      return false;
    }
    if (this->stamp != other.stamp) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveBall_SendGoal_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveBall_SendGoal_Response_

// alias to use template instance with default allocator
using MoveBall_SendGoal_Response =
  boccia_interfaces::action::MoveBall_SendGoal_Response_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace boccia_interfaces


// Include directives for member types
// Member 'info'
#include "service_msgs/msg/detail/service_event_info__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__boccia_interfaces__action__MoveBall_SendGoal_Event __attribute__((deprecated))
#else
# define DEPRECATED__boccia_interfaces__action__MoveBall_SendGoal_Event __declspec(deprecated)
#endif

namespace boccia_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveBall_SendGoal_Event_
{
  using Type = MoveBall_SendGoal_Event_<ContainerAllocator>;

  explicit MoveBall_SendGoal_Event_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : info(_init)
  {
    (void)_init;
  }

  explicit MoveBall_SendGoal_Event_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : info(_alloc, _init)
  {
    (void)_init;
  }

  // field types and members
  using _info_type =
    service_msgs::msg::ServiceEventInfo_<ContainerAllocator>;
  _info_type info;
  using _request_type =
    rosidl_runtime_cpp::BoundedVector<boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator>, 1, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator>>>;
  _request_type request;
  using _response_type =
    rosidl_runtime_cpp::BoundedVector<boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator>, 1, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator>>>;
  _response_type response;

  // setters for named parameter idiom
  Type & set__info(
    const service_msgs::msg::ServiceEventInfo_<ContainerAllocator> & _arg)
  {
    this->info = _arg;
    return *this;
  }
  Type & set__request(
    const rosidl_runtime_cpp::BoundedVector<boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator>, 1, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<boccia_interfaces::action::MoveBall_SendGoal_Request_<ContainerAllocator>>> & _arg)
  {
    this->request = _arg;
    return *this;
  }
  Type & set__response(
    const rosidl_runtime_cpp::BoundedVector<boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator>, 1, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<boccia_interfaces::action::MoveBall_SendGoal_Response_<ContainerAllocator>>> & _arg)
  {
    this->response = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    boccia_interfaces::action::MoveBall_SendGoal_Event_<ContainerAllocator> *;
  using ConstRawPtr =
    const boccia_interfaces::action::MoveBall_SendGoal_Event_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_SendGoal_Event_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_SendGoal_Event_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_SendGoal_Event_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_SendGoal_Event_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_SendGoal_Event_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_SendGoal_Event_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_SendGoal_Event_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_SendGoal_Event_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_SendGoal_Event
    std::shared_ptr<boccia_interfaces::action::MoveBall_SendGoal_Event_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_SendGoal_Event
    std::shared_ptr<boccia_interfaces::action::MoveBall_SendGoal_Event_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveBall_SendGoal_Event_ & other) const
  {
    if (this->info != other.info) {
      return false;
    }
    if (this->request != other.request) {
      return false;
    }
    if (this->response != other.response) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveBall_SendGoal_Event_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveBall_SendGoal_Event_

// alias to use template instance with default allocator
using MoveBall_SendGoal_Event =
  boccia_interfaces::action::MoveBall_SendGoal_Event_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace boccia_interfaces

namespace boccia_interfaces
{

namespace action
{

struct MoveBall_SendGoal
{
  using Request = boccia_interfaces::action::MoveBall_SendGoal_Request;
  using Response = boccia_interfaces::action::MoveBall_SendGoal_Response;
  using Event = boccia_interfaces::action::MoveBall_SendGoal_Event;
};

}  // namespace action

}  // namespace boccia_interfaces


// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__boccia_interfaces__action__MoveBall_GetResult_Request __attribute__((deprecated))
#else
# define DEPRECATED__boccia_interfaces__action__MoveBall_GetResult_Request __declspec(deprecated)
#endif

namespace boccia_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveBall_GetResult_Request_
{
  using Type = MoveBall_GetResult_Request_<ContainerAllocator>;

  explicit MoveBall_GetResult_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_init)
  {
    (void)_init;
  }

  explicit MoveBall_GetResult_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_alloc, _init)
  {
    (void)_init;
  }

  // field types and members
  using _goal_id_type =
    unique_identifier_msgs::msg::UUID_<ContainerAllocator>;
  _goal_id_type goal_id;

  // setters for named parameter idiom
  Type & set__goal_id(
    const unique_identifier_msgs::msg::UUID_<ContainerAllocator> & _arg)
  {
    this->goal_id = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_GetResult_Request
    std::shared_ptr<boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_GetResult_Request
    std::shared_ptr<boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveBall_GetResult_Request_ & other) const
  {
    if (this->goal_id != other.goal_id) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveBall_GetResult_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveBall_GetResult_Request_

// alias to use template instance with default allocator
using MoveBall_GetResult_Request =
  boccia_interfaces::action::MoveBall_GetResult_Request_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace boccia_interfaces


// Include directives for member types
// Member 'result'
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__boccia_interfaces__action__MoveBall_GetResult_Response __attribute__((deprecated))
#else
# define DEPRECATED__boccia_interfaces__action__MoveBall_GetResult_Response __declspec(deprecated)
#endif

namespace boccia_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveBall_GetResult_Response_
{
  using Type = MoveBall_GetResult_Response_<ContainerAllocator>;

  explicit MoveBall_GetResult_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : result(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->status = 0;
    }
  }

  explicit MoveBall_GetResult_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : result(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->status = 0;
    }
  }

  // field types and members
  using _status_type =
    int8_t;
  _status_type status;
  using _result_type =
    boccia_interfaces::action::MoveBall_Result_<ContainerAllocator>;
  _result_type result;

  // setters for named parameter idiom
  Type & set__status(
    const int8_t & _arg)
  {
    this->status = _arg;
    return *this;
  }
  Type & set__result(
    const boccia_interfaces::action::MoveBall_Result_<ContainerAllocator> & _arg)
  {
    this->result = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_GetResult_Response
    std::shared_ptr<boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_GetResult_Response
    std::shared_ptr<boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveBall_GetResult_Response_ & other) const
  {
    if (this->status != other.status) {
      return false;
    }
    if (this->result != other.result) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveBall_GetResult_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveBall_GetResult_Response_

// alias to use template instance with default allocator
using MoveBall_GetResult_Response =
  boccia_interfaces::action::MoveBall_GetResult_Response_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace boccia_interfaces


// Include directives for member types
// Member 'info'
// already included above
// #include "service_msgs/msg/detail/service_event_info__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__boccia_interfaces__action__MoveBall_GetResult_Event __attribute__((deprecated))
#else
# define DEPRECATED__boccia_interfaces__action__MoveBall_GetResult_Event __declspec(deprecated)
#endif

namespace boccia_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveBall_GetResult_Event_
{
  using Type = MoveBall_GetResult_Event_<ContainerAllocator>;

  explicit MoveBall_GetResult_Event_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : info(_init)
  {
    (void)_init;
  }

  explicit MoveBall_GetResult_Event_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : info(_alloc, _init)
  {
    (void)_init;
  }

  // field types and members
  using _info_type =
    service_msgs::msg::ServiceEventInfo_<ContainerAllocator>;
  _info_type info;
  using _request_type =
    rosidl_runtime_cpp::BoundedVector<boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator>, 1, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator>>>;
  _request_type request;
  using _response_type =
    rosidl_runtime_cpp::BoundedVector<boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator>, 1, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator>>>;
  _response_type response;

  // setters for named parameter idiom
  Type & set__info(
    const service_msgs::msg::ServiceEventInfo_<ContainerAllocator> & _arg)
  {
    this->info = _arg;
    return *this;
  }
  Type & set__request(
    const rosidl_runtime_cpp::BoundedVector<boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator>, 1, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<boccia_interfaces::action::MoveBall_GetResult_Request_<ContainerAllocator>>> & _arg)
  {
    this->request = _arg;
    return *this;
  }
  Type & set__response(
    const rosidl_runtime_cpp::BoundedVector<boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator>, 1, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<boccia_interfaces::action::MoveBall_GetResult_Response_<ContainerAllocator>>> & _arg)
  {
    this->response = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    boccia_interfaces::action::MoveBall_GetResult_Event_<ContainerAllocator> *;
  using ConstRawPtr =
    const boccia_interfaces::action::MoveBall_GetResult_Event_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_GetResult_Event_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_GetResult_Event_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_GetResult_Event_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_GetResult_Event_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_GetResult_Event_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_GetResult_Event_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_GetResult_Event_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_GetResult_Event_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_GetResult_Event
    std::shared_ptr<boccia_interfaces::action::MoveBall_GetResult_Event_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_GetResult_Event
    std::shared_ptr<boccia_interfaces::action::MoveBall_GetResult_Event_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveBall_GetResult_Event_ & other) const
  {
    if (this->info != other.info) {
      return false;
    }
    if (this->request != other.request) {
      return false;
    }
    if (this->response != other.response) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveBall_GetResult_Event_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveBall_GetResult_Event_

// alias to use template instance with default allocator
using MoveBall_GetResult_Event =
  boccia_interfaces::action::MoveBall_GetResult_Event_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace boccia_interfaces

namespace boccia_interfaces
{

namespace action
{

struct MoveBall_GetResult
{
  using Request = boccia_interfaces::action::MoveBall_GetResult_Request;
  using Response = boccia_interfaces::action::MoveBall_GetResult_Response;
  using Event = boccia_interfaces::action::MoveBall_GetResult_Event;
};

}  // namespace action

}  // namespace boccia_interfaces


// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.hpp"
// Member 'feedback'
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__boccia_interfaces__action__MoveBall_FeedbackMessage __attribute__((deprecated))
#else
# define DEPRECATED__boccia_interfaces__action__MoveBall_FeedbackMessage __declspec(deprecated)
#endif

namespace boccia_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveBall_FeedbackMessage_
{
  using Type = MoveBall_FeedbackMessage_<ContainerAllocator>;

  explicit MoveBall_FeedbackMessage_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_init),
    feedback(_init)
  {
    (void)_init;
  }

  explicit MoveBall_FeedbackMessage_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_alloc, _init),
    feedback(_alloc, _init)
  {
    (void)_init;
  }

  // field types and members
  using _goal_id_type =
    unique_identifier_msgs::msg::UUID_<ContainerAllocator>;
  _goal_id_type goal_id;
  using _feedback_type =
    boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator>;
  _feedback_type feedback;

  // setters for named parameter idiom
  Type & set__goal_id(
    const unique_identifier_msgs::msg::UUID_<ContainerAllocator> & _arg)
  {
    this->goal_id = _arg;
    return *this;
  }
  Type & set__feedback(
    const boccia_interfaces::action::MoveBall_Feedback_<ContainerAllocator> & _arg)
  {
    this->feedback = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    boccia_interfaces::action::MoveBall_FeedbackMessage_<ContainerAllocator> *;
  using ConstRawPtr =
    const boccia_interfaces::action::MoveBall_FeedbackMessage_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_FeedbackMessage_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<boccia_interfaces::action::MoveBall_FeedbackMessage_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_FeedbackMessage_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_FeedbackMessage_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      boccia_interfaces::action::MoveBall_FeedbackMessage_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<boccia_interfaces::action::MoveBall_FeedbackMessage_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_FeedbackMessage_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<boccia_interfaces::action::MoveBall_FeedbackMessage_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_FeedbackMessage
    std::shared_ptr<boccia_interfaces::action::MoveBall_FeedbackMessage_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__boccia_interfaces__action__MoveBall_FeedbackMessage
    std::shared_ptr<boccia_interfaces::action::MoveBall_FeedbackMessage_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveBall_FeedbackMessage_ & other) const
  {
    if (this->goal_id != other.goal_id) {
      return false;
    }
    if (this->feedback != other.feedback) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveBall_FeedbackMessage_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveBall_FeedbackMessage_

// alias to use template instance with default allocator
using MoveBall_FeedbackMessage =
  boccia_interfaces::action::MoveBall_FeedbackMessage_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace boccia_interfaces

#include "action_msgs/srv/cancel_goal.hpp"
#include "action_msgs/msg/goal_info.hpp"
#include "action_msgs/msg/goal_status_array.hpp"

namespace boccia_interfaces
{

namespace action
{

struct MoveBall
{
  /// The goal message defined in the action definition.
  using Goal = boccia_interfaces::action::MoveBall_Goal;
  /// The result message defined in the action definition.
  using Result = boccia_interfaces::action::MoveBall_Result;
  /// The feedback message defined in the action definition.
  using Feedback = boccia_interfaces::action::MoveBall_Feedback;

  struct Impl
  {
    /// The send_goal service using a wrapped version of the goal message as a request.
    using SendGoalService = boccia_interfaces::action::MoveBall_SendGoal;
    /// The get_result service using a wrapped version of the result message as a response.
    using GetResultService = boccia_interfaces::action::MoveBall_GetResult;
    /// The feedback message with generic fields which wraps the feedback message.
    using FeedbackMessage = boccia_interfaces::action::MoveBall_FeedbackMessage;

    /// The generic service to cancel a goal.
    using CancelGoalService = action_msgs::srv::CancelGoal;
    /// The generic message for the status of a goal.
    using GoalStatusMessage = action_msgs::msg::GoalStatusArray;
  };
};

typedef struct MoveBall MoveBall;

}  // namespace action

}  // namespace boccia_interfaces

#endif  // BOCCIA_INTERFACES__ACTION__DETAIL__MOVE_BALL__STRUCT_HPP_
