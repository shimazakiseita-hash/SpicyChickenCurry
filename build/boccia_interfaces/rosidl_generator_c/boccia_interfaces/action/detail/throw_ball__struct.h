// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from boccia_interfaces:action/ThrowBall.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "boccia_interfaces/action/throw_ball.h"


#ifndef BOCCIA_INTERFACES__ACTION__DETAIL__THROW_BALL__STRUCT_H_
#define BOCCIA_INTERFACES__ACTION__DETAIL__THROW_BALL__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Constant 'STYLE_OVERHAND'.
enum
{
  boccia_interfaces__action__ThrowBall_Goal__STYLE_OVERHAND = 0
};

/// Constant 'STYLE_UNDERHAND'.
enum
{
  boccia_interfaces__action__ThrowBall_Goal__STYLE_UNDERHAND = 1
};

/// Constant 'STYLE_AUTO'.
enum
{
  boccia_interfaces__action__ThrowBall_Goal__STYLE_AUTO = 2
};

// Include directives for member types
// Member 'ball'
// Member 'obstacles'
#include "boccia_interfaces/msg/detail/ball__struct.h"
// Member 'target'
#include "geometry_msgs/msg/detail/point__struct.h"

/// Struct defined in action/ThrowBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__ThrowBall_Goal
{
  /// 投げるボール (ふつうはコートの外の「ボール置き場」にあるもの)
  boccia_interfaces__msg__Ball ball;
  /// 他のボール (つかみに行くときに避ける)
  boccia_interfaces__msg__Ball__Sequence obstacles;
  uint8_t style;
  /// 狙って投げるか. true なら target に落ちるように、投げ方などをサーバが決める
  bool aim;
  /// 落としたい位置 (base_link. z は使わない)
  geometry_msgs__msg__Point target;
  /// 投げる向き (base_link の x 軸から反時計回り. 根元の旋回関節の角度になる)
  double direction;
  /// 振る速さ (肩の関節の角速度. 速いほど遠くへ飛ぶ)
  double swing_speed;
  /// 指を開く角度 (この tilt の角度を通るときに開く. 0 = 腕が真上)
  double release_tilt;
  /// 指を開く指令を、計算した時刻よりこれだけ早く出す (指が開くまでの遅れを補う. 0 なら補わない)
  double release_lead;
} boccia_interfaces__action__ThrowBall_Goal;

// Struct for a sequence of boccia_interfaces__action__ThrowBall_Goal.
typedef struct boccia_interfaces__action__ThrowBall_Goal__Sequence
{
  boccia_interfaces__action__ThrowBall_Goal * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__ThrowBall_Goal__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'message'
#include "rosidl_runtime_c/string.h"
// Member 'predicted_landing'
// already included above
// #include "geometry_msgs/msg/detail/point__struct.h"

/// Struct defined in action/ThrowBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__ThrowBall_Result
{
  bool success;
  rosidl_runtime_c__String message;
  /// 指が実際に開き始めたときの tilt の角度 (release_tilt とのずれが、離すタイミングのずれ)
  double actual_release_tilt;
  /// 離した瞬間のボールの位置・速度から計算した、落ちる位置の予想 (base_link)
  /// (指が開く遅れなどを入れていないので、実際とは数 cm ずれる)
  geometry_msgs__msg__Point predicted_landing;
  /// 実際に使った投げ方 (aim: true のときは、サーバが表から決めた値)
  uint8_t style;
  double direction;
  double swing_speed;
  double release_tilt;
  /// aim: true のとき、表から予想されるばらつき (目標からのずれの目安)
  double expected_spread;
} boccia_interfaces__action__ThrowBall_Result;

// Struct for a sequence of boccia_interfaces__action__ThrowBall_Result.
typedef struct boccia_interfaces__action__ThrowBall_Result__Sequence
{
  boccia_interfaces__action__ThrowBall_Result * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__ThrowBall_Result__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'stage'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in action/ThrowBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__ThrowBall_Feedback
{
  rosidl_runtime_c__String stage;
} boccia_interfaces__action__ThrowBall_Feedback;

// Struct for a sequence of boccia_interfaces__action__ThrowBall_Feedback.
typedef struct boccia_interfaces__action__ThrowBall_Feedback__Sequence
{
  boccia_interfaces__action__ThrowBall_Feedback * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__ThrowBall_Feedback__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'goal'
#include "boccia_interfaces/action/detail/throw_ball__struct.h"

/// Struct defined in action/ThrowBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__ThrowBall_SendGoal_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
  boccia_interfaces__action__ThrowBall_Goal goal;
} boccia_interfaces__action__ThrowBall_SendGoal_Request;

// Struct for a sequence of boccia_interfaces__action__ThrowBall_SendGoal_Request.
typedef struct boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence
{
  boccia_interfaces__action__ThrowBall_SendGoal_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.h"

/// Struct defined in action/ThrowBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__ThrowBall_SendGoal_Response
{
  bool accepted;
  builtin_interfaces__msg__Time stamp;
} boccia_interfaces__action__ThrowBall_SendGoal_Response;

// Struct for a sequence of boccia_interfaces__action__ThrowBall_SendGoal_Response.
typedef struct boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence
{
  boccia_interfaces__action__ThrowBall_SendGoal_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'info'
#include "service_msgs/msg/detail/service_event_info__struct.h"

// constants for array fields with an upper bound
// request
enum
{
  boccia_interfaces__action__ThrowBall_SendGoal_Event__request__MAX_SIZE = 1
};
// response
enum
{
  boccia_interfaces__action__ThrowBall_SendGoal_Event__response__MAX_SIZE = 1
};

/// Struct defined in action/ThrowBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__ThrowBall_SendGoal_Event
{
  service_msgs__msg__ServiceEventInfo info;
  boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence request;
  boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence response;
} boccia_interfaces__action__ThrowBall_SendGoal_Event;

// Struct for a sequence of boccia_interfaces__action__ThrowBall_SendGoal_Event.
typedef struct boccia_interfaces__action__ThrowBall_SendGoal_Event__Sequence
{
  boccia_interfaces__action__ThrowBall_SendGoal_Event * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__ThrowBall_SendGoal_Event__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"

/// Struct defined in action/ThrowBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__ThrowBall_GetResult_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
} boccia_interfaces__action__ThrowBall_GetResult_Request;

// Struct for a sequence of boccia_interfaces__action__ThrowBall_GetResult_Request.
typedef struct boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence
{
  boccia_interfaces__action__ThrowBall_GetResult_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'result'
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__struct.h"

/// Struct defined in action/ThrowBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__ThrowBall_GetResult_Response
{
  int8_t status;
  boccia_interfaces__action__ThrowBall_Result result;
} boccia_interfaces__action__ThrowBall_GetResult_Response;

// Struct for a sequence of boccia_interfaces__action__ThrowBall_GetResult_Response.
typedef struct boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence
{
  boccia_interfaces__action__ThrowBall_GetResult_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'info'
// already included above
// #include "service_msgs/msg/detail/service_event_info__struct.h"

// constants for array fields with an upper bound
// request
enum
{
  boccia_interfaces__action__ThrowBall_GetResult_Event__request__MAX_SIZE = 1
};
// response
enum
{
  boccia_interfaces__action__ThrowBall_GetResult_Event__response__MAX_SIZE = 1
};

/// Struct defined in action/ThrowBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__ThrowBall_GetResult_Event
{
  service_msgs__msg__ServiceEventInfo info;
  boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence request;
  boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence response;
} boccia_interfaces__action__ThrowBall_GetResult_Event;

// Struct for a sequence of boccia_interfaces__action__ThrowBall_GetResult_Event.
typedef struct boccia_interfaces__action__ThrowBall_GetResult_Event__Sequence
{
  boccia_interfaces__action__ThrowBall_GetResult_Event * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__ThrowBall_GetResult_Event__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'feedback'
// already included above
// #include "boccia_interfaces/action/detail/throw_ball__struct.h"

/// Struct defined in action/ThrowBall in the package boccia_interfaces.
typedef struct boccia_interfaces__action__ThrowBall_FeedbackMessage
{
  unique_identifier_msgs__msg__UUID goal_id;
  boccia_interfaces__action__ThrowBall_Feedback feedback;
} boccia_interfaces__action__ThrowBall_FeedbackMessage;

// Struct for a sequence of boccia_interfaces__action__ThrowBall_FeedbackMessage.
typedef struct boccia_interfaces__action__ThrowBall_FeedbackMessage__Sequence
{
  boccia_interfaces__action__ThrowBall_FeedbackMessage * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} boccia_interfaces__action__ThrowBall_FeedbackMessage__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // BOCCIA_INTERFACES__ACTION__DETAIL__THROW_BALL__STRUCT_H_
