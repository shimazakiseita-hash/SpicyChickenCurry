// generated from rosidl_typesupport_cpp/resource/idl__type_support.cpp.em
// with input from boccia_interfaces:action/MoveBall.idl
// generated code does not contain a copyright notice

#include "cstddef"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "boccia_interfaces/action/detail/move_ball__functions.h"
#include "boccia_interfaces/action/detail/move_ball__struct.hpp"
#include "rosidl_typesupport_cpp/identifier.hpp"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_c/type_support_map.h"
#include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
#include "rosidl_typesupport_cpp/visibility_control.h"
#include "rosidl_typesupport_interface/macros.h"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

typedef struct _MoveBall_Goal_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _MoveBall_Goal_type_support_ids_t;

static const _MoveBall_Goal_type_support_ids_t _MoveBall_Goal_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _MoveBall_Goal_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _MoveBall_Goal_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _MoveBall_Goal_type_support_symbol_names_t _MoveBall_Goal_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, action, MoveBall_Goal)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, action, MoveBall_Goal)),
  }
};

typedef struct _MoveBall_Goal_type_support_data_t
{
  void * data[2];
} _MoveBall_Goal_type_support_data_t;

static _MoveBall_Goal_type_support_data_t _MoveBall_Goal_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _MoveBall_Goal_message_typesupport_map = {
  2,
  "boccia_interfaces",
  &_MoveBall_Goal_message_typesupport_ids.typesupport_identifier[0],
  &_MoveBall_Goal_message_typesupport_symbol_names.symbol_name[0],
  &_MoveBall_Goal_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t MoveBall_Goal_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_MoveBall_Goal_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &boccia_interfaces__action__MoveBall_Goal__get_type_hash,
  &boccia_interfaces__action__MoveBall_Goal__get_type_description,
  &boccia_interfaces__action__MoveBall_Goal__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<boccia_interfaces::action::MoveBall_Goal>()
{
  return &::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_Goal_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall_Goal)() {
  return get_message_type_support_handle<boccia_interfaces::action::MoveBall_Goal>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__functions.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

typedef struct _MoveBall_Result_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _MoveBall_Result_type_support_ids_t;

static const _MoveBall_Result_type_support_ids_t _MoveBall_Result_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _MoveBall_Result_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _MoveBall_Result_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _MoveBall_Result_type_support_symbol_names_t _MoveBall_Result_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, action, MoveBall_Result)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, action, MoveBall_Result)),
  }
};

typedef struct _MoveBall_Result_type_support_data_t
{
  void * data[2];
} _MoveBall_Result_type_support_data_t;

static _MoveBall_Result_type_support_data_t _MoveBall_Result_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _MoveBall_Result_message_typesupport_map = {
  2,
  "boccia_interfaces",
  &_MoveBall_Result_message_typesupport_ids.typesupport_identifier[0],
  &_MoveBall_Result_message_typesupport_symbol_names.symbol_name[0],
  &_MoveBall_Result_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t MoveBall_Result_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_MoveBall_Result_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &boccia_interfaces__action__MoveBall_Result__get_type_hash,
  &boccia_interfaces__action__MoveBall_Result__get_type_description,
  &boccia_interfaces__action__MoveBall_Result__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<boccia_interfaces::action::MoveBall_Result>()
{
  return &::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_Result_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall_Result)() {
  return get_message_type_support_handle<boccia_interfaces::action::MoveBall_Result>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__functions.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

typedef struct _MoveBall_Feedback_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _MoveBall_Feedback_type_support_ids_t;

static const _MoveBall_Feedback_type_support_ids_t _MoveBall_Feedback_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _MoveBall_Feedback_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _MoveBall_Feedback_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _MoveBall_Feedback_type_support_symbol_names_t _MoveBall_Feedback_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, action, MoveBall_Feedback)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, action, MoveBall_Feedback)),
  }
};

typedef struct _MoveBall_Feedback_type_support_data_t
{
  void * data[2];
} _MoveBall_Feedback_type_support_data_t;

static _MoveBall_Feedback_type_support_data_t _MoveBall_Feedback_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _MoveBall_Feedback_message_typesupport_map = {
  2,
  "boccia_interfaces",
  &_MoveBall_Feedback_message_typesupport_ids.typesupport_identifier[0],
  &_MoveBall_Feedback_message_typesupport_symbol_names.symbol_name[0],
  &_MoveBall_Feedback_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t MoveBall_Feedback_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_MoveBall_Feedback_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &boccia_interfaces__action__MoveBall_Feedback__get_type_hash,
  &boccia_interfaces__action__MoveBall_Feedback__get_type_description,
  &boccia_interfaces__action__MoveBall_Feedback__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<boccia_interfaces::action::MoveBall_Feedback>()
{
  return &::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_Feedback_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall_Feedback)() {
  return get_message_type_support_handle<boccia_interfaces::action::MoveBall_Feedback>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__functions.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

typedef struct _MoveBall_SendGoal_Request_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _MoveBall_SendGoal_Request_type_support_ids_t;

static const _MoveBall_SendGoal_Request_type_support_ids_t _MoveBall_SendGoal_Request_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _MoveBall_SendGoal_Request_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _MoveBall_SendGoal_Request_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _MoveBall_SendGoal_Request_type_support_symbol_names_t _MoveBall_SendGoal_Request_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, action, MoveBall_SendGoal_Request)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, action, MoveBall_SendGoal_Request)),
  }
};

typedef struct _MoveBall_SendGoal_Request_type_support_data_t
{
  void * data[2];
} _MoveBall_SendGoal_Request_type_support_data_t;

static _MoveBall_SendGoal_Request_type_support_data_t _MoveBall_SendGoal_Request_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _MoveBall_SendGoal_Request_message_typesupport_map = {
  2,
  "boccia_interfaces",
  &_MoveBall_SendGoal_Request_message_typesupport_ids.typesupport_identifier[0],
  &_MoveBall_SendGoal_Request_message_typesupport_symbol_names.symbol_name[0],
  &_MoveBall_SendGoal_Request_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t MoveBall_SendGoal_Request_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_MoveBall_SendGoal_Request_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &boccia_interfaces__action__MoveBall_SendGoal_Request__get_type_hash,
  &boccia_interfaces__action__MoveBall_SendGoal_Request__get_type_description,
  &boccia_interfaces__action__MoveBall_SendGoal_Request__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<boccia_interfaces::action::MoveBall_SendGoal_Request>()
{
  return &::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_SendGoal_Request_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall_SendGoal_Request)() {
  return get_message_type_support_handle<boccia_interfaces::action::MoveBall_SendGoal_Request>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__functions.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

typedef struct _MoveBall_SendGoal_Response_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _MoveBall_SendGoal_Response_type_support_ids_t;

static const _MoveBall_SendGoal_Response_type_support_ids_t _MoveBall_SendGoal_Response_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _MoveBall_SendGoal_Response_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _MoveBall_SendGoal_Response_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _MoveBall_SendGoal_Response_type_support_symbol_names_t _MoveBall_SendGoal_Response_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, action, MoveBall_SendGoal_Response)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, action, MoveBall_SendGoal_Response)),
  }
};

typedef struct _MoveBall_SendGoal_Response_type_support_data_t
{
  void * data[2];
} _MoveBall_SendGoal_Response_type_support_data_t;

static _MoveBall_SendGoal_Response_type_support_data_t _MoveBall_SendGoal_Response_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _MoveBall_SendGoal_Response_message_typesupport_map = {
  2,
  "boccia_interfaces",
  &_MoveBall_SendGoal_Response_message_typesupport_ids.typesupport_identifier[0],
  &_MoveBall_SendGoal_Response_message_typesupport_symbol_names.symbol_name[0],
  &_MoveBall_SendGoal_Response_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t MoveBall_SendGoal_Response_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_MoveBall_SendGoal_Response_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &boccia_interfaces__action__MoveBall_SendGoal_Response__get_type_hash,
  &boccia_interfaces__action__MoveBall_SendGoal_Response__get_type_description,
  &boccia_interfaces__action__MoveBall_SendGoal_Response__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<boccia_interfaces::action::MoveBall_SendGoal_Response>()
{
  return &::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_SendGoal_Response_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall_SendGoal_Response)() {
  return get_message_type_support_handle<boccia_interfaces::action::MoveBall_SendGoal_Response>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__functions.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

typedef struct _MoveBall_SendGoal_Event_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _MoveBall_SendGoal_Event_type_support_ids_t;

static const _MoveBall_SendGoal_Event_type_support_ids_t _MoveBall_SendGoal_Event_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _MoveBall_SendGoal_Event_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _MoveBall_SendGoal_Event_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _MoveBall_SendGoal_Event_type_support_symbol_names_t _MoveBall_SendGoal_Event_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, action, MoveBall_SendGoal_Event)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, action, MoveBall_SendGoal_Event)),
  }
};

typedef struct _MoveBall_SendGoal_Event_type_support_data_t
{
  void * data[2];
} _MoveBall_SendGoal_Event_type_support_data_t;

static _MoveBall_SendGoal_Event_type_support_data_t _MoveBall_SendGoal_Event_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _MoveBall_SendGoal_Event_message_typesupport_map = {
  2,
  "boccia_interfaces",
  &_MoveBall_SendGoal_Event_message_typesupport_ids.typesupport_identifier[0],
  &_MoveBall_SendGoal_Event_message_typesupport_symbol_names.symbol_name[0],
  &_MoveBall_SendGoal_Event_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t MoveBall_SendGoal_Event_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_MoveBall_SendGoal_Event_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &boccia_interfaces__action__MoveBall_SendGoal_Event__get_type_hash,
  &boccia_interfaces__action__MoveBall_SendGoal_Event__get_type_description,
  &boccia_interfaces__action__MoveBall_SendGoal_Event__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<boccia_interfaces::action::MoveBall_SendGoal_Event>()
{
  return &::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_SendGoal_Event_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall_SendGoal_Event)() {
  return get_message_type_support_handle<boccia_interfaces::action::MoveBall_SendGoal_Event>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
#include "rosidl_runtime_c/service_type_support_struct.h"
#include "rosidl_typesupport_cpp/service_type_support.hpp"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
#include "rosidl_typesupport_cpp/service_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

typedef struct _MoveBall_SendGoal_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _MoveBall_SendGoal_type_support_ids_t;

static const _MoveBall_SendGoal_type_support_ids_t _MoveBall_SendGoal_service_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _MoveBall_SendGoal_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _MoveBall_SendGoal_type_support_symbol_names_t;
#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _MoveBall_SendGoal_type_support_symbol_names_t _MoveBall_SendGoal_service_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, action, MoveBall_SendGoal)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, action, MoveBall_SendGoal)),
  }
};

typedef struct _MoveBall_SendGoal_type_support_data_t
{
  void * data[2];
} _MoveBall_SendGoal_type_support_data_t;

static _MoveBall_SendGoal_type_support_data_t _MoveBall_SendGoal_service_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _MoveBall_SendGoal_service_typesupport_map = {
  2,
  "boccia_interfaces",
  &_MoveBall_SendGoal_service_typesupport_ids.typesupport_identifier[0],
  &_MoveBall_SendGoal_service_typesupport_symbol_names.symbol_name[0],
  &_MoveBall_SendGoal_service_typesupport_data.data[0],
};

static const rosidl_service_type_support_t MoveBall_SendGoal_service_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_MoveBall_SendGoal_service_typesupport_map),
  ::rosidl_typesupport_cpp::get_service_typesupport_handle_function,
  ::rosidl_typesupport_cpp::get_message_type_support_handle<boccia_interfaces::action::MoveBall_SendGoal_Request>(),
  ::rosidl_typesupport_cpp::get_message_type_support_handle<boccia_interfaces::action::MoveBall_SendGoal_Response>(),
  ::rosidl_typesupport_cpp::get_message_type_support_handle<boccia_interfaces::action::MoveBall_SendGoal_Event>(),
  &::rosidl_typesupport_cpp::service_create_event_message<boccia_interfaces::action::MoveBall_SendGoal>,
  &::rosidl_typesupport_cpp::service_destroy_event_message<boccia_interfaces::action::MoveBall_SendGoal>,
  &boccia_interfaces__action__MoveBall_SendGoal__get_type_hash,
  &boccia_interfaces__action__MoveBall_SendGoal__get_type_description,
  &boccia_interfaces__action__MoveBall_SendGoal__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_service_type_support_t *
get_service_type_support_handle<boccia_interfaces::action::MoveBall_SendGoal>()
{
  return &::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_SendGoal_service_type_support_handle;
}

}  // namespace rosidl_typesupport_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall_SendGoal)() {
  return ::rosidl_typesupport_cpp::get_service_type_support_handle<boccia_interfaces::action::MoveBall_SendGoal>();
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__functions.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

typedef struct _MoveBall_GetResult_Request_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _MoveBall_GetResult_Request_type_support_ids_t;

static const _MoveBall_GetResult_Request_type_support_ids_t _MoveBall_GetResult_Request_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _MoveBall_GetResult_Request_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _MoveBall_GetResult_Request_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _MoveBall_GetResult_Request_type_support_symbol_names_t _MoveBall_GetResult_Request_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, action, MoveBall_GetResult_Request)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, action, MoveBall_GetResult_Request)),
  }
};

typedef struct _MoveBall_GetResult_Request_type_support_data_t
{
  void * data[2];
} _MoveBall_GetResult_Request_type_support_data_t;

static _MoveBall_GetResult_Request_type_support_data_t _MoveBall_GetResult_Request_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _MoveBall_GetResult_Request_message_typesupport_map = {
  2,
  "boccia_interfaces",
  &_MoveBall_GetResult_Request_message_typesupport_ids.typesupport_identifier[0],
  &_MoveBall_GetResult_Request_message_typesupport_symbol_names.symbol_name[0],
  &_MoveBall_GetResult_Request_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t MoveBall_GetResult_Request_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_MoveBall_GetResult_Request_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &boccia_interfaces__action__MoveBall_GetResult_Request__get_type_hash,
  &boccia_interfaces__action__MoveBall_GetResult_Request__get_type_description,
  &boccia_interfaces__action__MoveBall_GetResult_Request__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<boccia_interfaces::action::MoveBall_GetResult_Request>()
{
  return &::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_GetResult_Request_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall_GetResult_Request)() {
  return get_message_type_support_handle<boccia_interfaces::action::MoveBall_GetResult_Request>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__functions.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

typedef struct _MoveBall_GetResult_Response_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _MoveBall_GetResult_Response_type_support_ids_t;

static const _MoveBall_GetResult_Response_type_support_ids_t _MoveBall_GetResult_Response_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _MoveBall_GetResult_Response_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _MoveBall_GetResult_Response_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _MoveBall_GetResult_Response_type_support_symbol_names_t _MoveBall_GetResult_Response_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, action, MoveBall_GetResult_Response)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, action, MoveBall_GetResult_Response)),
  }
};

typedef struct _MoveBall_GetResult_Response_type_support_data_t
{
  void * data[2];
} _MoveBall_GetResult_Response_type_support_data_t;

static _MoveBall_GetResult_Response_type_support_data_t _MoveBall_GetResult_Response_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _MoveBall_GetResult_Response_message_typesupport_map = {
  2,
  "boccia_interfaces",
  &_MoveBall_GetResult_Response_message_typesupport_ids.typesupport_identifier[0],
  &_MoveBall_GetResult_Response_message_typesupport_symbol_names.symbol_name[0],
  &_MoveBall_GetResult_Response_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t MoveBall_GetResult_Response_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_MoveBall_GetResult_Response_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &boccia_interfaces__action__MoveBall_GetResult_Response__get_type_hash,
  &boccia_interfaces__action__MoveBall_GetResult_Response__get_type_description,
  &boccia_interfaces__action__MoveBall_GetResult_Response__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<boccia_interfaces::action::MoveBall_GetResult_Response>()
{
  return &::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_GetResult_Response_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall_GetResult_Response)() {
  return get_message_type_support_handle<boccia_interfaces::action::MoveBall_GetResult_Response>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__functions.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

typedef struct _MoveBall_GetResult_Event_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _MoveBall_GetResult_Event_type_support_ids_t;

static const _MoveBall_GetResult_Event_type_support_ids_t _MoveBall_GetResult_Event_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _MoveBall_GetResult_Event_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _MoveBall_GetResult_Event_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _MoveBall_GetResult_Event_type_support_symbol_names_t _MoveBall_GetResult_Event_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, action, MoveBall_GetResult_Event)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, action, MoveBall_GetResult_Event)),
  }
};

typedef struct _MoveBall_GetResult_Event_type_support_data_t
{
  void * data[2];
} _MoveBall_GetResult_Event_type_support_data_t;

static _MoveBall_GetResult_Event_type_support_data_t _MoveBall_GetResult_Event_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _MoveBall_GetResult_Event_message_typesupport_map = {
  2,
  "boccia_interfaces",
  &_MoveBall_GetResult_Event_message_typesupport_ids.typesupport_identifier[0],
  &_MoveBall_GetResult_Event_message_typesupport_symbol_names.symbol_name[0],
  &_MoveBall_GetResult_Event_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t MoveBall_GetResult_Event_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_MoveBall_GetResult_Event_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &boccia_interfaces__action__MoveBall_GetResult_Event__get_type_hash,
  &boccia_interfaces__action__MoveBall_GetResult_Event__get_type_description,
  &boccia_interfaces__action__MoveBall_GetResult_Event__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<boccia_interfaces::action::MoveBall_GetResult_Event>()
{
  return &::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_GetResult_Event_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall_GetResult_Event)() {
  return get_message_type_support_handle<boccia_interfaces::action::MoveBall_GetResult_Event>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "rosidl_typesupport_cpp/service_type_support.hpp"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/service_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

typedef struct _MoveBall_GetResult_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _MoveBall_GetResult_type_support_ids_t;

static const _MoveBall_GetResult_type_support_ids_t _MoveBall_GetResult_service_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _MoveBall_GetResult_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _MoveBall_GetResult_type_support_symbol_names_t;
#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _MoveBall_GetResult_type_support_symbol_names_t _MoveBall_GetResult_service_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, action, MoveBall_GetResult)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, action, MoveBall_GetResult)),
  }
};

typedef struct _MoveBall_GetResult_type_support_data_t
{
  void * data[2];
} _MoveBall_GetResult_type_support_data_t;

static _MoveBall_GetResult_type_support_data_t _MoveBall_GetResult_service_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _MoveBall_GetResult_service_typesupport_map = {
  2,
  "boccia_interfaces",
  &_MoveBall_GetResult_service_typesupport_ids.typesupport_identifier[0],
  &_MoveBall_GetResult_service_typesupport_symbol_names.symbol_name[0],
  &_MoveBall_GetResult_service_typesupport_data.data[0],
};

static const rosidl_service_type_support_t MoveBall_GetResult_service_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_MoveBall_GetResult_service_typesupport_map),
  ::rosidl_typesupport_cpp::get_service_typesupport_handle_function,
  ::rosidl_typesupport_cpp::get_message_type_support_handle<boccia_interfaces::action::MoveBall_GetResult_Request>(),
  ::rosidl_typesupport_cpp::get_message_type_support_handle<boccia_interfaces::action::MoveBall_GetResult_Response>(),
  ::rosidl_typesupport_cpp::get_message_type_support_handle<boccia_interfaces::action::MoveBall_GetResult_Event>(),
  &::rosidl_typesupport_cpp::service_create_event_message<boccia_interfaces::action::MoveBall_GetResult>,
  &::rosidl_typesupport_cpp::service_destroy_event_message<boccia_interfaces::action::MoveBall_GetResult>,
  &boccia_interfaces__action__MoveBall_GetResult__get_type_hash,
  &boccia_interfaces__action__MoveBall_GetResult__get_type_description,
  &boccia_interfaces__action__MoveBall_GetResult__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_service_type_support_t *
get_service_type_support_handle<boccia_interfaces::action::MoveBall_GetResult>()
{
  return &::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_GetResult_service_type_support_handle;
}

}  // namespace rosidl_typesupport_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall_GetResult)() {
  return ::rosidl_typesupport_cpp::get_service_type_support_handle<boccia_interfaces::action::MoveBall_GetResult>();
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__functions.h"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

typedef struct _MoveBall_FeedbackMessage_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _MoveBall_FeedbackMessage_type_support_ids_t;

static const _MoveBall_FeedbackMessage_type_support_ids_t _MoveBall_FeedbackMessage_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _MoveBall_FeedbackMessage_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _MoveBall_FeedbackMessage_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _MoveBall_FeedbackMessage_type_support_symbol_names_t _MoveBall_FeedbackMessage_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, boccia_interfaces, action, MoveBall_FeedbackMessage)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, boccia_interfaces, action, MoveBall_FeedbackMessage)),
  }
};

typedef struct _MoveBall_FeedbackMessage_type_support_data_t
{
  void * data[2];
} _MoveBall_FeedbackMessage_type_support_data_t;

static _MoveBall_FeedbackMessage_type_support_data_t _MoveBall_FeedbackMessage_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _MoveBall_FeedbackMessage_message_typesupport_map = {
  2,
  "boccia_interfaces",
  &_MoveBall_FeedbackMessage_message_typesupport_ids.typesupport_identifier[0],
  &_MoveBall_FeedbackMessage_message_typesupport_symbol_names.symbol_name[0],
  &_MoveBall_FeedbackMessage_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t MoveBall_FeedbackMessage_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_MoveBall_FeedbackMessage_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &boccia_interfaces__action__MoveBall_FeedbackMessage__get_type_hash,
  &boccia_interfaces__action__MoveBall_FeedbackMessage__get_type_description,
  &boccia_interfaces__action__MoveBall_FeedbackMessage__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<boccia_interfaces::action::MoveBall_FeedbackMessage>()
{
  return &::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_FeedbackMessage_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall_FeedbackMessage)() {
  return get_message_type_support_handle<boccia_interfaces::action::MoveBall_FeedbackMessage>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

#include "action_msgs/msg/goal_status_array.hpp"
#include "action_msgs/srv/cancel_goal.hpp"
// already included above
// #include "boccia_interfaces/action/detail/move_ball__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
#include "rosidl_runtime_c/action_type_support_struct.h"
#include "rosidl_typesupport_cpp/action_type_support.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_cpp/service_type_support.hpp"

namespace boccia_interfaces
{

namespace action
{

namespace rosidl_typesupport_cpp
{

static rosidl_action_type_support_t MoveBall_action_type_support_handle = {
  NULL, NULL, NULL, NULL, NULL,
  &boccia_interfaces__action__MoveBall__get_type_hash,
  &boccia_interfaces__action__MoveBall__get_type_description,
  &boccia_interfaces__action__MoveBall__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace action

}  // namespace boccia_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_action_type_support_t *
get_action_type_support_handle<boccia_interfaces::action::MoveBall>()
{
  using ::boccia_interfaces::action::rosidl_typesupport_cpp::MoveBall_action_type_support_handle;
  // Thread-safe by always writing the same values to the static struct
  MoveBall_action_type_support_handle.goal_service_type_support = get_service_type_support_handle<::boccia_interfaces::action::MoveBall::Impl::SendGoalService>();
  MoveBall_action_type_support_handle.result_service_type_support = get_service_type_support_handle<::boccia_interfaces::action::MoveBall::Impl::GetResultService>();
  MoveBall_action_type_support_handle.cancel_service_type_support = get_service_type_support_handle<::boccia_interfaces::action::MoveBall::Impl::CancelGoalService>();
  MoveBall_action_type_support_handle.feedback_message_type_support = get_message_type_support_handle<::boccia_interfaces::action::MoveBall::Impl::FeedbackMessage>();
  MoveBall_action_type_support_handle.status_message_type_support = get_message_type_support_handle<::boccia_interfaces::action::MoveBall::Impl::GoalStatusMessage>();
  return &MoveBall_action_type_support_handle;
}

}  // namespace rosidl_typesupport_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_action_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__ACTION_SYMBOL_NAME(rosidl_typesupport_cpp, boccia_interfaces, action, MoveBall)() {
  return ::rosidl_typesupport_cpp::get_action_type_support_handle<boccia_interfaces::action::MoveBall>();
}

#ifdef __cplusplus
}
#endif
