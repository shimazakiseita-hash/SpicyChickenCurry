// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from boccia_interfaces:action/MoveBall.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/action/move_ball.h"


#ifndef BOCCIA_INTERFACES__ACTION__DETAIL__MOVE_BALL__STRUCT_H_
#define BOCCIA_INTERFACES__ACTION__DETAIL__MOVE_BALL__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Constant 'MODE_PLACE'.
enum
{
  boccia_interfaces__action__MoveBall_Goal__MODE_PLACE = 0
};

/// Constant 'MODE_PUSH'.
enum
{
  boccia_interfaces__action__MoveBall_Goal__MODE_PUSH = 1
};

// Include directives for member types
// Member 'ball'
// Member 'obstacles'
#include "boccia_interfaces/msg/detail/ball__struct.h"
// Member 'target'
#include "geometry_msgs/msg/detail/point__struct.h"
// Member 'target_frame'
#include "rosidl_runtime_c/string.h"

/// Struct defined in action/MoveBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__MoveBall_Goal
{
  /// 動かすボール (検出結果の Ball をそのまま入れる)
  boccia_interfaces__msg__Ball ball;
  /// 目標位置 (target_frame の座標系、z は無視してコート面に置く)
  geometry_msgs__msg__Point target;
  rosidl_runtime_c__String target_frame;
  uint8_t mode;
  /// 他のボール (動かすボール以外). アームはこれらを障害物として避け、
  /// 指が他のボールに当たらない手首の向きを選ぶ. 位置は ball と同じ座標系 (base_link)
  boccia_interfaces__msg__Ball__Sequence obstacles;
} boccia_interfaces__action__MoveBall_Goal;

// Struct for a sequence of boccia_interfaces__action__MoveBall_Goal.
typedef struct boccia_interfaces__action__MoveBall_Goal__Sequence
{
  boccia_interfaces__action__MoveBall_Goal * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__MoveBall_Goal__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'message'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in action/MoveBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__MoveBall_Result
{
  bool success;
  rosidl_runtime_c__String message;
} boccia_interfaces__action__MoveBall_Result;

// Struct for a sequence of boccia_interfaces__action__MoveBall_Result.
typedef struct boccia_interfaces__action__MoveBall_Result__Sequence
{
  boccia_interfaces__action__MoveBall_Result * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__MoveBall_Result__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'stage'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in action/MoveBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__MoveBall_Feedback
{
  rosidl_runtime_c__String stage;
} boccia_interfaces__action__MoveBall_Feedback;

// Struct for a sequence of boccia_interfaces__action__MoveBall_Feedback.
typedef struct boccia_interfaces__action__MoveBall_Feedback__Sequence
{
  boccia_interfaces__action__MoveBall_Feedback * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__MoveBall_Feedback__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'goal'
#include "boccia_interfaces/action/detail/move_ball__struct.h"

/// Struct defined in action/MoveBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__MoveBall_SendGoal_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
  boccia_interfaces__action__MoveBall_Goal goal;
} boccia_interfaces__action__MoveBall_SendGoal_Request;

// Struct for a sequence of boccia_interfaces__action__MoveBall_SendGoal_Request.
typedef struct boccia_interfaces__action__MoveBall_SendGoal_Request__Sequence
{
  boccia_interfaces__action__MoveBall_SendGoal_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__MoveBall_SendGoal_Request__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.h"

/// Struct defined in action/MoveBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__MoveBall_SendGoal_Response
{
  bool accepted;
  builtin_interfaces__msg__Time stamp;
} boccia_interfaces__action__MoveBall_SendGoal_Response;

// Struct for a sequence of boccia_interfaces__action__MoveBall_SendGoal_Response.
typedef struct boccia_interfaces__action__MoveBall_SendGoal_Response__Sequence
{
  boccia_interfaces__action__MoveBall_SendGoal_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__MoveBall_SendGoal_Response__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'info'
#include "service_msgs/msg/detail/service_event_info__struct.h"

// constants for array fields with an upper bound
// request
enum
{
  boccia_interfaces__action__MoveBall_SendGoal_Event__request__MAX_SIZE = 1
};
// response
enum
{
  boccia_interfaces__action__MoveBall_SendGoal_Event__response__MAX_SIZE = 1
};

/// Struct defined in action/MoveBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__MoveBall_SendGoal_Event
{
  service_msgs__msg__ServiceEventInfo info;
  boccia_interfaces__action__MoveBall_SendGoal_Request__Sequence request;
  boccia_interfaces__action__MoveBall_SendGoal_Response__Sequence response;
} boccia_interfaces__action__MoveBall_SendGoal_Event;

// Struct for a sequence of boccia_interfaces__action__MoveBall_SendGoal_Event.
typedef struct boccia_interfaces__action__MoveBall_SendGoal_Event__Sequence
{
  boccia_interfaces__action__MoveBall_SendGoal_Event * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__MoveBall_SendGoal_Event__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"

/// Struct defined in action/MoveBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__MoveBall_GetResult_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
} boccia_interfaces__action__MoveBall_GetResult_Request;

// Struct for a sequence of boccia_interfaces__action__MoveBall_GetResult_Request.
typedef struct boccia_interfaces__action__MoveBall_GetResult_Request__Sequence
{
  boccia_interfaces__action__MoveBall_GetResult_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__MoveBall_GetResult_Request__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'result'
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.h"

/// Struct defined in action/MoveBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__MoveBall_GetResult_Response
{
  int8_t status;
  boccia_interfaces__action__MoveBall_Result result;
} boccia_interfaces__action__MoveBall_GetResult_Response;

// Struct for a sequence of boccia_interfaces__action__MoveBall_GetResult_Response.
typedef struct boccia_interfaces__action__MoveBall_GetResult_Response__Sequence
{
  boccia_interfaces__action__MoveBall_GetResult_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__MoveBall_GetResult_Response__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'info'
// already included above
// #include "service_msgs/msg/detail/service_event_info__struct.h"

// constants for array fields with an upper bound
// request
enum
{
  boccia_interfaces__action__MoveBall_GetResult_Event__request__MAX_SIZE = 1
};
// response
enum
{
  boccia_interfaces__action__MoveBall_GetResult_Event__response__MAX_SIZE = 1
};

/// Struct defined in action/MoveBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__MoveBall_GetResult_Event
{
  service_msgs__msg__ServiceEventInfo info;
  boccia_interfaces__action__MoveBall_GetResult_Request__Sequence request;
  boccia_interfaces__action__MoveBall_GetResult_Response__Sequence response;
} boccia_interfaces__action__MoveBall_GetResult_Event;

// Struct for a sequence of boccia_interfaces__action__MoveBall_GetResult_Event.
typedef struct boccia_interfaces__action__MoveBall_GetResult_Event__Sequence
{
  boccia_interfaces__action__MoveBall_GetResult_Event * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__MoveBall_GetResult_Event__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'feedback'
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.h"

/// Struct defined in action/MoveBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__MoveBall_FeedbackMessage
{
  unique_identifier_msgs__msg__UUID goal_id;
  boccia_interfaces__action__MoveBall_Feedback feedback;
} boccia_interfaces__action__MoveBall_FeedbackMessage;

// Struct for a sequence of boccia_interfaces__action__MoveBall_FeedbackMessage.
typedef struct boccia_interfaces__action__MoveBall_FeedbackMessage__Sequence
{
  boccia_interfaces__action__MoveBall_FeedbackMessage * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__MoveBall_FeedbackMessage__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // BOCCIA_INTERFACES__ACTION__DETAIL__MOVE_BALL__STRUCT_H_
