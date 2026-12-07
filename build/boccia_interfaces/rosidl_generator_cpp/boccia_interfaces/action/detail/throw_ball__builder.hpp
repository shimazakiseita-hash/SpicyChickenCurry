// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from boccia_interfaces:action/ThrowBall.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/action/throw_ball.hpp"


#ifndef BOCCIA_INTERFACES__ACTION__DETAIL__THROW_BALL__BUILDER_HPP_
#define BOCCIA_INTERFACES__ACTION__DETAIL__THROW_BALL__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "boccia_interfaces/action/detail/throw_ball__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_ThrowBall_Goal_release_lead
{
public:
  explicit Init_ThrowBall_Goal_release_lead(::boccia_interfaces::action::ThrowBall_Goal & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::ThrowBall_Goal release_lead(::boccia_interfaces::action::ThrowBall_Goal::_release_lead_type arg)
  {
    msg_.release_lead = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Goal msg_;
};

class Init_ThrowBall_Goal_release_tilt
{
public:
  explicit Init_ThrowBall_Goal_release_tilt(::boccia_interfaces::action::ThrowBall_Goal & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Goal_release_lead release_tilt(::boccia_interfaces::action::ThrowBall_Goal::_release_tilt_type arg)
  {
    msg_.release_tilt = std::move(arg);
    return Init_ThrowBall_Goal_release_lead(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Goal msg_;
};

class Init_ThrowBall_Goal_swing_speed
{
public:
  explicit Init_ThrowBall_Goal_swing_speed(::boccia_interfaces::action::ThrowBall_Goal & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Goal_release_tilt swing_speed(::boccia_interfaces::action::ThrowBall_Goal::_swing_speed_type arg)
  {
    msg_.swing_speed = std::move(arg);
    return Init_ThrowBall_Goal_release_tilt(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Goal msg_;
};

class Init_ThrowBall_Goal_direction
{
public:
  explicit Init_ThrowBall_Goal_direction(::boccia_interfaces::action::ThrowBall_Goal & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Goal_swing_speed direction(::boccia_interfaces::action::ThrowBall_Goal::_direction_type arg)
  {
    msg_.direction = std::move(arg);
    return Init_ThrowBall_Goal_swing_speed(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Goal msg_;
};

class Init_ThrowBall_Goal_target
{
public:
  explicit Init_ThrowBall_Goal_target(::boccia_interfaces::action::ThrowBall_Goal & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Goal_direction target(::boccia_interfaces::action::ThrowBall_Goal::_target_type arg)
  {
    msg_.target = std::move(arg);
    return Init_ThrowBall_Goal_direction(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Goal msg_;
};

class Init_ThrowBall_Goal_aim
{
public:
  explicit Init_ThrowBall_Goal_aim(::boccia_interfaces::action::ThrowBall_Goal & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Goal_target aim(::boccia_interfaces::action::ThrowBall_Goal::_aim_type arg)
  {
    msg_.aim = std::move(arg);
    return Init_ThrowBall_Goal_target(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Goal msg_;
};

class Init_ThrowBall_Goal_style
{
public:
  explicit Init_ThrowBall_Goal_style(::boccia_interfaces::action::ThrowBall_Goal & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Goal_aim style(::boccia_interfaces::action::ThrowBall_Goal::_style_type arg)
  {
    msg_.style = std::move(arg);
    return Init_ThrowBall_Goal_aim(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Goal msg_;
};

class Init_ThrowBall_Goal_obstacles
{
public:
  explicit Init_ThrowBall_Goal_obstacles(::boccia_interfaces::action::ThrowBall_Goal & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Goal_style obstacles(::boccia_interfaces::action::ThrowBall_Goal::_obstacles_type arg)
  {
    msg_.obstacles = std::move(arg);
    return Init_ThrowBall_Goal_style(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Goal msg_;
};

class Init_ThrowBall_Goal_ball
{
public:
  Init_ThrowBall_Goal_ball()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ThrowBall_Goal_obstacles ball(::boccia_interfaces::action::ThrowBall_Goal::_ball_type arg)
  {
    msg_.ball = std::move(arg);
    return Init_ThrowBall_Goal_obstacles(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Goal msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::ThrowBall_Goal>()
{
  return boccia_interfaces::action::builder::Init_ThrowBall_Goal_ball();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_ThrowBall_Result_expected_spread
{
public:
  explicit Init_ThrowBall_Result_expected_spread(::boccia_interfaces::action::ThrowBall_Result & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::ThrowBall_Result expected_spread(::boccia_interfaces::action::ThrowBall_Result::_expected_spread_type arg)
  {
    msg_.expected_spread = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Result msg_;
};

class Init_ThrowBall_Result_release_tilt
{
public:
  explicit Init_ThrowBall_Result_release_tilt(::boccia_interfaces::action::ThrowBall_Result & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Result_expected_spread release_tilt(::boccia_interfaces::action::ThrowBall_Result::_release_tilt_type arg)
  {
    msg_.release_tilt = std::move(arg);
    return Init_ThrowBall_Result_expected_spread(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Result msg_;
};

class Init_ThrowBall_Result_swing_speed
{
public:
  explicit Init_ThrowBall_Result_swing_speed(::boccia_interfaces::action::ThrowBall_Result & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Result_release_tilt swing_speed(::boccia_interfaces::action::ThrowBall_Result::_swing_speed_type arg)
  {
    msg_.swing_speed = std::move(arg);
    return Init_ThrowBall_Result_release_tilt(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Result msg_;
};

class Init_ThrowBall_Result_direction
{
public:
  explicit Init_ThrowBall_Result_direction(::boccia_interfaces::action::ThrowBall_Result & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Result_swing_speed direction(::boccia_interfaces::action::ThrowBall_Result::_direction_type arg)
  {
    msg_.direction = std::move(arg);
    return Init_ThrowBall_Result_swing_speed(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Result msg_;
};

class Init_ThrowBall_Result_style
{
public:
  explicit Init_ThrowBall_Result_style(::boccia_interfaces::action::ThrowBall_Result & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Result_direction style(::boccia_interfaces::action::ThrowBall_Result::_style_type arg)
  {
    msg_.style = std::move(arg);
    return Init_ThrowBall_Result_direction(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Result msg_;
};

class Init_ThrowBall_Result_predicted_landing
{
public:
  explicit Init_ThrowBall_Result_predicted_landing(::boccia_interfaces::action::ThrowBall_Result & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Result_style predicted_landing(::boccia_interfaces::action::ThrowBall_Result::_predicted_landing_type arg)
  {
    msg_.predicted_landing = std::move(arg);
    return Init_ThrowBall_Result_style(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Result msg_;
};

class Init_ThrowBall_Result_actual_release_tilt
{
public:
  explicit Init_ThrowBall_Result_actual_release_tilt(::boccia_interfaces::action::ThrowBall_Result & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Result_predicted_landing actual_release_tilt(::boccia_interfaces::action::ThrowBall_Result::_actual_release_tilt_type arg)
  {
    msg_.actual_release_tilt = std::move(arg);
    return Init_ThrowBall_Result_predicted_landing(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Result msg_;
};

class Init_ThrowBall_Result_message
{
public:
  explicit Init_ThrowBall_Result_message(::boccia_interfaces::action::ThrowBall_Result & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_Result_actual_release_tilt message(::boccia_interfaces::action::ThrowBall_Result::_message_type arg)
  {
    msg_.message = std::move(arg);
    return Init_ThrowBall_Result_actual_release_tilt(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Result msg_;
};

class Init_ThrowBall_Result_success
{
public:
  Init_ThrowBall_Result_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ThrowBall_Result_message success(::boccia_interfaces::action::ThrowBall_Result::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_ThrowBall_Result_message(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Result msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::ThrowBall_Result>()
{
  return boccia_interfaces::action::builder::Init_ThrowBall_Result_success();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_ThrowBall_Feedback_stage
{
public:
  Init_ThrowBall_Feedback_stage()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::boccia_interfaces::action::ThrowBall_Feedback stage(::boccia_interfaces::action::ThrowBall_Feedback::_stage_type arg)
  {
    msg_.stage = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_Feedback msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::ThrowBall_Feedback>()
{
  return boccia_interfaces::action::builder::Init_ThrowBall_Feedback_stage();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_ThrowBall_SendGoal_Request_goal
{
public:
  explicit Init_ThrowBall_SendGoal_Request_goal(::boccia_interfaces::action::ThrowBall_SendGoal_Request & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::ThrowBall_SendGoal_Request goal(::boccia_interfaces::action::ThrowBall_SendGoal_Request::_goal_type arg)
  {
    msg_.goal = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_SendGoal_Request msg_;
};

class Init_ThrowBall_SendGoal_Request_goal_id
{
public:
  Init_ThrowBall_SendGoal_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ThrowBall_SendGoal_Request_goal goal_id(::boccia_interfaces::action::ThrowBall_SendGoal_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_ThrowBall_SendGoal_Request_goal(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_SendGoal_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::ThrowBall_SendGoal_Request>()
{
  return boccia_interfaces::action::builder::Init_ThrowBall_SendGoal_Request_goal_id();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_ThrowBall_SendGoal_Response_stamp
{
public:
  explicit Init_ThrowBall_SendGoal_Response_stamp(::boccia_interfaces::action::ThrowBall_SendGoal_Response & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::ThrowBall_SendGoal_Response stamp(::boccia_interfaces::action::ThrowBall_SendGoal_Response::_stamp_type arg)
  {
    msg_.stamp = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_SendGoal_Response msg_;
};

class Init_ThrowBall_SendGoal_Response_accepted
{
public:
  Init_ThrowBall_SendGoal_Response_accepted()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ThrowBall_SendGoal_Response_stamp accepted(::boccia_interfaces::action::ThrowBall_SendGoal_Response::_accepted_type arg)
  {
    msg_.accepted = std::move(arg);
    return Init_ThrowBall_SendGoal_Response_stamp(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_SendGoal_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::ThrowBall_SendGoal_Response>()
{
  return boccia_interfaces::action::builder::Init_ThrowBall_SendGoal_Response_accepted();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_ThrowBall_SendGoal_Event_response
{
public:
  explicit Init_ThrowBall_SendGoal_Event_response(::boccia_interfaces::action::ThrowBall_SendGoal_Event & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::ThrowBall_SendGoal_Event response(::boccia_interfaces::action::ThrowBall_SendGoal_Event::_response_type arg)
  {
    msg_.response = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_SendGoal_Event msg_;
};

class Init_ThrowBall_SendGoal_Event_request
{
public:
  explicit Init_ThrowBall_SendGoal_Event_request(::boccia_interfaces::action::ThrowBall_SendGoal_Event & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_SendGoal_Event_response request(::boccia_interfaces::action::ThrowBall_SendGoal_Event::_request_type arg)
  {
    msg_.request = std::move(arg);
    return Init_ThrowBall_SendGoal_Event_response(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_SendGoal_Event msg_;
};

class Init_ThrowBall_SendGoal_Event_info
{
public:
  Init_ThrowBall_SendGoal_Event_info()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ThrowBall_SendGoal_Event_request info(::boccia_interfaces::action::ThrowBall_SendGoal_Event::_info_type arg)
  {
    msg_.info = std::move(arg);
    return Init_ThrowBall_SendGoal_Event_request(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_SendGoal_Event msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::ThrowBall_SendGoal_Event>()
{
  return boccia_interfaces::action::builder::Init_ThrowBall_SendGoal_Event_info();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_ThrowBall_GetResult_Request_goal_id
{
public:
  Init_ThrowBall_GetResult_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::boccia_interfaces::action::ThrowBall_GetResult_Request goal_id(::boccia_interfaces::action::ThrowBall_GetResult_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_GetResult_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::ThrowBall_GetResult_Request>()
{
  return boccia_interfaces::action::builder::Init_ThrowBall_GetResult_Request_goal_id();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_ThrowBall_GetResult_Response_result
{
public:
  explicit Init_ThrowBall_GetResult_Response_result(::boccia_interfaces::action::ThrowBall_GetResult_Response & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::ThrowBall_GetResult_Response result(::boccia_interfaces::action::ThrowBall_GetResult_Response::_result_type arg)
  {
    msg_.result = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_GetResult_Response msg_;
};

class Init_ThrowBall_GetResult_Response_status
{
public:
  Init_ThrowBall_GetResult_Response_status()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ThrowBall_GetResult_Response_result status(::boccia_interfaces::action::ThrowBall_GetResult_Response::_status_type arg)
  {
    msg_.status = std::move(arg);
    return Init_ThrowBall_GetResult_Response_result(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_GetResult_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::ThrowBall_GetResult_Response>()
{
  return boccia_interfaces::action::builder::Init_ThrowBall_GetResult_Response_status();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_ThrowBall_GetResult_Event_response
{
public:
  explicit Init_ThrowBall_GetResult_Event_response(::boccia_interfaces::action::ThrowBall_GetResult_Event & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::ThrowBall_GetResult_Event response(::boccia_interfaces::action::ThrowBall_GetResult_Event::_response_type arg)
  {
    msg_.response = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_GetResult_Event msg_;
};

class Init_ThrowBall_GetResult_Event_request
{
public:
  explicit Init_ThrowBall_GetResult_Event_request(::boccia_interfaces::action::ThrowBall_GetResult_Event & msg)
  : msg_(msg)
  {}
  Init_ThrowBall_GetResult_Event_response request(::boccia_interfaces::action::ThrowBall_GetResult_Event::_request_type arg)
  {
    msg_.request = std::move(arg);
    return Init_ThrowBall_GetResult_Event_response(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_GetResult_Event msg_;
};

class Init_ThrowBall_GetResult_Event_info
{
public:
  Init_ThrowBall_GetResult_Event_info()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ThrowBall_GetResult_Event_request info(::boccia_interfaces::action::ThrowBall_GetResult_Event::_info_type arg)
  {
    msg_.info = std::move(arg);
    return Init_ThrowBall_GetResult_Event_request(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_GetResult_Event msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::ThrowBall_GetResult_Event>()
{
  return boccia_interfaces::action::builder::Init_ThrowBall_GetResult_Event_info();
}

}  // namespace boccia_interfaces


namespace boccia_interfaces
{

namespace action
{

namespace builder
{

class Init_ThrowBall_FeedbackMessage_feedback
{
public:
  explicit Init_ThrowBall_FeedbackMessage_feedback(::boccia_interfaces::action::ThrowBall_FeedbackMessage & msg)
  : msg_(msg)
  {}
  ::boccia_interfaces::action::ThrowBall_FeedbackMessage feedback(::boccia_interfaces::action::ThrowBall_FeedbackMessage::_feedback_type arg)
  {
    msg_.feedback = std::move(arg);
    return std::move(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_FeedbackMessage msg_;
};

class Init_ThrowBall_FeedbackMessage_goal_id
{
public:
  Init_ThrowBall_FeedbackMessage_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ThrowBall_FeedbackMessage_feedback goal_id(::boccia_interfaces::action::ThrowBall_FeedbackMessage::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_ThrowBall_FeedbackMessage_feedback(msg_);
  }

private:
  ::boccia_interfaces::action::ThrowBall_FeedbackMessage msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::boccia_interfaces::action::ThrowBall_FeedbackMessage>()
{
  return boccia_interfaces::action::builder::Init_ThrowBall_FeedbackMessage_goal_id();
}

}  // namespace boccia_interfaces

#endif  // BOCCIA_INTERFACES__ACTION__DETAIL__THROW_BALL__BUILDER_HPP_
