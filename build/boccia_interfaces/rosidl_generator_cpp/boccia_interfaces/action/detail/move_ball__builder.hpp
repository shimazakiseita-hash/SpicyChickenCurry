// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from boccia_interfaces:action/MoveBall.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/action/move_ball.hpp"


#ifndef BOCCIA_INTERFACES__ACTION__DETAIL__MOVE_BALL__BUILDER_HPP_
#define BOCCIA_INTERFACES__ACTION__DETAIL__MOVE_BALL__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "boccia_interfaces/action/detail/move_ball__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveBall_Goal_obstacles
{
public:
  explicit Init_MoveBall_Goal_obstacles(::boccia_interfaces::action::MoveBall_Goal & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::MoveBall_Goal obstacles(::boccia_interfaces::action::MoveBall_Goal::_obstacles_type arg)
  {
    msg_.obstacles = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_Goal msg_;
};

class Init_MoveBall_Goal_mode
{
public:
  explicit Init_MoveBall_Goal_mode(::boccia_interfaces::action::MoveBall_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveBall_Goal_obstacles mode(::boccia_interfaces::action::MoveBall_Goal::_mode_type arg)
  {
    msg_.mode = std::move(arg);
    return Init_MoveBall_Goal_obstacles(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_Goal msg_;
};

class Init_MoveBall_Goal_target_frame
{
public:
  explicit Init_MoveBall_Goal_target_frame(::boccia_interfaces::action::MoveBall_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveBall_Goal_mode target_frame(::boccia_interfaces::action::MoveBall_Goal::_target_frame_type arg)
  {
    msg_.target_frame = std::move(arg);
    return Init_MoveBall_Goal_mode(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_Goal msg_;
};

class Init_MoveBall_Goal_target
{
public:
  explicit Init_MoveBall_Goal_target(::boccia_interfaces::action::MoveBall_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveBall_Goal_target_frame target(::boccia_interfaces::action::MoveBall_Goal::_target_type arg)
  {
    msg_.target = std::move(arg);
    return Init_MoveBall_Goal_target_frame(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_Goal msg_;
};

class Init_MoveBall_Goal_ball
{
public:
  Init_MoveBall_Goal_ball()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveBall_Goal_target ball(::boccia_interfaces::action::MoveBall_Goal::_ball_type arg)
  {
    msg_.ball = std::move(arg);
    return Init_MoveBall_Goal_target(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_Goal msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::MoveBall_Goal>()
{
  return boccia_interfaces::action::builder::Init_MoveBall_Goal_ball();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveBall_Result_message
{
public:
  explicit Init_MoveBall_Result_message(::boccia_interfaces::action::MoveBall_Result & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::MoveBall_Result message(::boccia_interfaces::action::MoveBall_Result::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_Result msg_;
};

class Init_MoveBall_Result_success
{
public:
  Init_MoveBall_Result_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveBall_Result_message success(::boccia_interfaces::action::MoveBall_Result::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_MoveBall_Result_message(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_Result msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::MoveBall_Result>()
{
  return boccia_interfaces::action::builder::Init_MoveBall_Result_success();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveBall_Feedback_stage
{
public:
  Init_MoveBall_Feedback_stage()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::boccia_interfaces::action::MoveBall_Feedback stage(::boccia_interfaces::action::MoveBall_Feedback::_stage_type arg)
  {
    msg_.stage = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_Feedback msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::MoveBall_Feedback>()
{
  return boccia_interfaces::action::builder::Init_MoveBall_Feedback_stage();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveBall_SendGoal_Request_goal
{
public:
  explicit Init_MoveBall_SendGoal_Request_goal(::boccia_interfaces::action::MoveBall_SendGoal_Request & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::MoveBall_SendGoal_Request goal(::boccia_interfaces::action::MoveBall_SendGoal_Request::_goal_type arg)
  {
    msg_.goal = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_SendGoal_Request msg_;
};

class Init_MoveBall_SendGoal_Request_goal_id
{
public:
  Init_MoveBall_SendGoal_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveBall_SendGoal_Request_goal goal_id(::boccia_interfaces::action::MoveBall_SendGoal_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_MoveBall_SendGoal_Request_goal(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_SendGoal_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::MoveBall_SendGoal_Request>()
{
  return boccia_interfaces::action::builder::Init_MoveBall_SendGoal_Request_goal_id();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveBall_SendGoal_Response_stamp
{
public:
  explicit Init_MoveBall_SendGoal_Response_stamp(::boccia_interfaces::action::MoveBall_SendGoal_Response & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::MoveBall_SendGoal_Response stamp(::boccia_interfaces::action::MoveBall_SendGoal_Response::_stamp_type arg)
  {
    msg_.stamp = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_SendGoal_Response msg_;
};

class Init_MoveBall_SendGoal_Response_accepted
{
public:
  Init_MoveBall_SendGoal_Response_accepted()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveBall_SendGoal_Response_stamp accepted(::boccia_interfaces::action::MoveBall_SendGoal_Response::_accepted_type arg)
  {
    msg_.accepted = std::move(arg);
    return Init_MoveBall_SendGoal_Response_stamp(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_SendGoal_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::MoveBall_SendGoal_Response>()
{
  return boccia_interfaces::action::builder::Init_MoveBall_SendGoal_Response_accepted();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveBall_SendGoal_Event_response
{
public:
  explicit Init_MoveBall_SendGoal_Event_response(::boccia_interfaces::action::MoveBall_SendGoal_Event & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::MoveBall_SendGoal_Event response(::boccia_interfaces::action::MoveBall_SendGoal_Event::_response_type arg)
  {
    msg_.response = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_SendGoal_Event msg_;
};

class Init_MoveBall_SendGoal_Event_request
{
public:
  explicit Init_MoveBall_SendGoal_Event_request(::boccia_interfaces::action::MoveBall_SendGoal_Event & msg)
  : msg_(msg)
  {}
  Init_MoveBall_SendGoal_Event_response request(::boccia_interfaces::action::MoveBall_SendGoal_Event::_request_type arg)
  {
    msg_.request = std::move(arg);
    return Init_MoveBall_SendGoal_Event_response(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_SendGoal_Event msg_;
};

class Init_MoveBall_SendGoal_Event_info
{
public:
  Init_MoveBall_SendGoal_Event_info()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveBall_SendGoal_Event_request info(::boccia_interfaces::action::MoveBall_SendGoal_Event::_info_type arg)
  {
    msg_.info = std::move(arg);
    return Init_MoveBall_SendGoal_Event_request(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_SendGoal_Event msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::MoveBall_SendGoal_Event>()
{
  return boccia_interfaces::action::builder::Init_MoveBall_SendGoal_Event_info();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveBall_GetResult_Request_goal_id
{
public:
  Init_MoveBall_GetResult_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::boccia_interfaces::action::MoveBall_GetResult_Request goal_id(::boccia_interfaces::action::MoveBall_GetResult_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_GetResult_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::MoveBall_GetResult_Request>()
{
  return boccia_interfaces::action::builder::Init_MoveBall_GetResult_Request_goal_id();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveBall_GetResult_Response_result
{
public:
  explicit Init_MoveBall_GetResult_Response_result(::boccia_interfaces::action::MoveBall_GetResult_Response & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::MoveBall_GetResult_Response result(::boccia_interfaces::action::MoveBall_GetResult_Response::_result_type arg)
  {
    msg_.result = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_GetResult_Response msg_;
};

class Init_MoveBall_GetResult_Response_status
{
public:
  Init_MoveBall_GetResult_Response_status()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveBall_GetResult_Response_result status(::boccia_interfaces::action::MoveBall_GetResult_Response::_status_type arg)
  {
    msg_.status = std::move(arg);
    return Init_MoveBall_GetResult_Response_result(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_GetResult_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::MoveBall_GetResult_Response>()
{
  return boccia_interfaces::action::builder::Init_MoveBall_GetResult_Response_status();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveBall_GetResult_Event_response
{
public:
  explicit Init_MoveBall_GetResult_Event_response(::boccia_interfaces::action::MoveBall_GetResult_Event & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::MoveBall_GetResult_Event response(::boccia_interfaces::action::MoveBall_GetResult_Event::_response_type arg)
  {
    msg_.response = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_GetResult_Event msg_;
};

class Init_MoveBall_GetResult_Event_request
{
public:
  explicit Init_MoveBall_GetResult_Event_request(::boccia_interfaces::action::MoveBall_GetResult_Event & msg)
  : msg_(msg)
  {}
  Init_MoveBall_GetResult_Event_response request(::boccia_interfaces::action::MoveBall_GetResult_Event::_request_type arg)
  {
    msg_.request = std::move(arg);
    return Init_MoveBall_GetResult_Event_response(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_GetResult_Event msg_;
};

class Init_MoveBall_GetResult_Event_info
{
public:
  Init_MoveBall_GetResult_Event_info()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveBall_GetResult_Event_request info(::boccia_interfaces::action::MoveBall_GetResult_Event::_info_type arg)
  {
    msg_.info = std::move(arg);
    return Init_MoveBall_GetResult_Event_request(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_GetResult_Event msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::MoveBall_GetResult_Event>()
{
  return boccia_interfaces::action::builder::Init_MoveBall_GetResult_Event_info();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveBall_FeedbackMessage_feedback
{
public:
  explicit Init_MoveBall_FeedbackMessage_feedback(::boccia_interfaces::action::MoveBall_FeedbackMessage & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::MoveBall_FeedbackMessage feedback(::boccia_interfaces::action::MoveBall_FeedbackMessage::_feedback_type arg)
  {
    msg_.feedback = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_FeedbackMessage msg_;
};

class Init_MoveBall_FeedbackMessage_goal_id
{
public:
  Init_MoveBall_FeedbackMessage_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveBall_FeedbackMessage_feedback goal_id(::boccia_interfaces::action::MoveBall_FeedbackMessage::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_MoveBall_FeedbackMessage_feedback(msg_);
  }

private:
  ::boccia_interfaces::action::MoveBall_FeedbackMessage msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::MoveBall_FeedbackMessage>()
{
  return boccia_interfaces::action::builder::Init_MoveBall_FeedbackMessage_goal_id();
}

}  // namespace boccia_interfaces

#endif  // BOCCIA_INTERFACES__ACTION__DETAIL__MOVE_BALL__BUILDER_HPP_
