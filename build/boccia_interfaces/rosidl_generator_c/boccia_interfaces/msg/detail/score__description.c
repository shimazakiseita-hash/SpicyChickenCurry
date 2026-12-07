// generated from rosidl_generator_c/resource/idl__description.c.em
// with input from boccia_interfaces:msg/Score.idl
// generated code does not contain a copyright notice

#include "boccia_interfaces/msg/detail/score__functions.h"

ROSIDL_GENERATOR_C_PUBLIC_boccia_interfaces
const rosidl_type_hash_t *
boccia_interfaces__msg__Score__get_type_hash(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_type_hash_t hash = {1, {
      0x3b, 0xb5, 0x5d, 0x67, 0xf8, 0xcc, 0x22, 0x43,
      0x50, 0xb4, 0x75, 0x4c, 0xa9, 0x3e, 0xc4, 0xae,
      0x71, 0xec, 0x85, 0x19, 0x3a, 0x41, 0x76, 0xf7,
      0x49, 0xf5, 0x38, 0x89, 0x0e, 0xb0, 0xfd, 0xf3,
    }};
  return &hash;
}

#include <assert.h>
#include <string.h>

// Include directives for referenced types
#include "boccia_interfaces/msg/detail/ball__functions.h"
#include "builtin_interfaces/msg/detail/time__functions.h"
#include "geometry_msgs/msg/detail/point__functions.h"
#include "std_msgs/msg/detail/header__functions.h"

// Hashes for external referenced types
#ifndef NDEBUG
static const rosidl_type_hash_t boccia_interfaces__msg__Ball__EXPECTED_HASH = {1, {
    0x32, 0xf0, 0x6a, 0x80, 0xbc, 0x45, 0x37, 0x55,
    0xca, 0xea, 0x90, 0x0c, 0xa0, 0x6b, 0xb6, 0xb5,
    0x36, 0x75, 0xa6, 0xf8, 0x45, 0xbe, 0x77, 0x8f,
    0x56, 0xd4, 0x87, 0x17, 0x41, 0x02, 0x24, 0x43,
  }};
static const rosidl_type_hash_t builtin_interfaces__msg__Time__EXPECTED_HASH = {1, {
    0xb1, 0x06, 0x23, 0x5e, 0x25, 0xa4, 0xc5, 0xed,
    0x35, 0x09, 0x8a, 0xa0, 0xa6, 0x1a, 0x3e, 0xe9,
    0xc9, 0xb1, 0x8d, 0x19, 0x7f, 0x39, 0x8b, 0x0e,
    0x42, 0x06, 0xce, 0xa9, 0xac, 0xf9, 0xc1, 0x97,
  }};
static const rosidl_type_hash_t geometry_msgs__msg__Point__EXPECTED_HASH = {1, {
    0x69, 0x63, 0x08, 0x48, 0x42, 0xa9, 0xb0, 0x44,
    0x94, 0xd6, 0xb2, 0x94, 0x1d, 0x11, 0x44, 0x47,
    0x08, 0xd8, 0x92, 0xda, 0x2f, 0x4b, 0x09, 0x84,
    0x3b, 0x9c, 0x43, 0xf4, 0x2a, 0x7f, 0x68, 0x81,
  }};
static const rosidl_type_hash_t std_msgs__msg__Header__EXPECTED_HASH = {1, {
    0xf4, 0x9f, 0xb3, 0xae, 0x2c, 0xf0, 0x70, 0xf7,
    0x93, 0x64, 0x5f, 0xf7, 0x49, 0x68, 0x3a, 0xc6,
    0xb0, 0x62, 0x03, 0xe4, 0x1c, 0x89, 0x1e, 0x17,
    0x70, 0x1b, 0x1c, 0xb5, 0x97, 0xce, 0x6a, 0x01,
  }};
#endif

static char boccia_interfaces__msg__Score__TYPE_NAME[] = "boccia_interfaces/msg/Score";
static char boccia_interfaces__msg__Ball__TYPE_NAME[] = "boccia_interfaces/msg/Ball";
static char builtin_interfaces__msg__Time__TYPE_NAME[] = "builtin_interfaces/msg/Time";
static char geometry_msgs__msg__Point__TYPE_NAME[] = "geometry_msgs/msg/Point";
static char std_msgs__msg__Header__TYPE_NAME[] = "std_msgs/msg/Header";

// Define type names, field names, and default values
static char boccia_interfaces__msg__Score__FIELD_NAME__header[] = "header";
static char boccia_interfaces__msg__Score__FIELD_NAME__jack_found[] = "jack_found";
static char boccia_interfaces__msg__Score__FIELD_NAME__jack_position[] = "jack_position";
static char boccia_interfaces__msg__Score__FIELD_NAME__balls[] = "balls";
static char boccia_interfaces__msg__Score__FIELD_NAME__distances[] = "distances";
static char boccia_interfaces__msg__Score__FIELD_NAME__closest_type[] = "closest_type";

static rosidl_runtime_c__type_description__Field boccia_interfaces__msg__Score__FIELDS[] = {
  {
    {boccia_interfaces__msg__Score__FIELD_NAME__header, 6, 6},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_NESTED_TYPE,
      0,
      0,
      {std_msgs__msg__Header__TYPE_NAME, 19, 19},
    },
    {NULL, 0, 0},
  },
  {
    {boccia_interfaces__msg__Score__FIELD_NAME__jack_found, 10, 10},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_BOOLEAN,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {boccia_interfaces__msg__Score__FIELD_NAME__jack_position, 13, 13},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_NESTED_TYPE,
      0,
      0,
      {geometry_msgs__msg__Point__TYPE_NAME, 23, 23},
    },
    {NULL, 0, 0},
  },
  {
    {boccia_interfaces__msg__Score__FIELD_NAME__balls, 5, 5},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_NESTED_TYPE_UNBOUNDED_SEQUENCE,
      0,
      0,
      {boccia_interfaces__msg__Ball__TYPE_NAME, 26, 26},
    },
    {NULL, 0, 0},
  },
  {
    {boccia_interfaces__msg__Score__FIELD_NAME__distances, 9, 9},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT_UNBOUNDED_SEQUENCE,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {boccia_interfaces__msg__Score__FIELD_NAME__closest_type, 12, 12},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_UINT8,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
};

static rosidl_runtime_c__type_description__IndividualTypeDescription boccia_interfaces__msg__Score__REFERENCED_TYPE_DESCRIPTIONS[] = {
  {
    {boccia_interfaces__msg__Ball__TYPE_NAME, 26, 26},
    {NULL, 0, 0},
  },
  {
    {builtin_interfaces__msg__Time__TYPE_NAME, 27, 27},
    {NULL, 0, 0},
  },
  {
    {geometry_msgs__msg__Point__TYPE_NAME, 23, 23},
    {NULL, 0, 0},
  },
  {
    {std_msgs__msg__Header__TYPE_NAME, 19, 19},
    {NULL, 0, 0},
  },
};

const rosidl_runtime_c__type_description__TypeDescription *
boccia_interfaces__msg__Score__get_type_description(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static bool constructed = false;
  static const rosidl_runtime_c__type_description__TypeDescription description = {
    {
      {boccia_interfaces__msg__Score__TYPE_NAME, 27, 27},
      {boccia_interfaces__msg__Score__FIELDS, 6, 6},
    },
    {boccia_interfaces__msg__Score__REFERENCED_TYPE_DESCRIPTIONS, 4, 4},
  };
  if (!constructed) {
    assert(0 == memcmp(&boccia_interfaces__msg__Ball__EXPECTED_HASH, boccia_interfaces__msg__Ball__get_type_hash(NULL), sizeof(rosidl_type_hash_t)));
    description.referenced_type_descriptions.data[0].fields = boccia_interfaces__msg__Ball__get_type_description(NULL)->type_description.fields;
    assert(0 == memcmp(&builtin_interfaces__msg__Time__EXPECTED_HASH, builtin_interfaces__msg__Time__get_type_hash(NULL), sizeof(rosidl_type_hash_t)));
    description.referenced_type_descriptions.data[1].fields = builtin_interfaces__msg__Time__get_type_description(NULL)->type_description.fields;
    assert(0 == memcmp(&geometry_msgs__msg__Point__EXPECTED_HASH, geometry_msgs__msg__Point__get_type_hash(NULL), sizeof(rosidl_type_hash_t)));
    description.referenced_type_descriptions.data[2].fields = geometry_msgs__msg__Point__get_type_description(NULL)->type_description.fields;
    assert(0 == memcmp(&std_msgs__msg__Header__EXPECTED_HASH, std_msgs__msg__Header__get_type_hash(NULL), sizeof(rosidl_type_hash_t)));
    description.referenced_type_descriptions.data[3].fields = std_msgs__msg__Header__get_type_description(NULL)->type_description.fields;
    constructed = true;
  }
  return &description;
}

static char toplevel_type_raw_source[] =
  "# \\xe3\\x82\\xb8\\xe3\\x83\\xa3\\xe3\\x83\\x83\\xe3\\x82\\xaf\\xe3\\x83\\x9c\\xe3\\x83\\xbc\\xe3\\x83\\xab\\xe3\\x81\\xa8\\xe5\\x90\\x84\\xe3\\x83\\x9c\\xe3\\x83\\xbc\\xe3\\x83\\xab\\xe3\\x81\\xae\\xe8\\xb7\\x9d\\xe9\\x9b\\xa2 (\\xe3\\x83\\x88\\xe3\\x83\\x94\\xe3\\x83\\x83\\xe3\\x82\\xaf /boccia/score)\n"
  "#\n"
  "# \\xe6\\xae\\xb5\\xe9\\x9a\\x8e 2 \\xe4\\xbb\\xa5\\xe9\\x99\\x8d\\xe3\\x81\\xae\\xe3\\x80\\x8c\\xe3\\x81\\xa9\\xe3\\x82\\x8c\\xe3\\x81\\xa0\\xe3\\x81\\x91\\xe8\\xbf\\x91\\xe3\\x81\\xa5\\xe3\\x81\\x91\\xe3\\x81\\x9f\\xe3\\x81\\x8b\\xe3\\x80\\x8d\\xe3\\x81\\xae\\xe8\\xa9\\x95\\xe4\\xbe\\xa1\\xe3\\x82\\x84\\xe3\\x80\\x81\\xe5\\xbc\\xb7\\xe5\\x8c\\x96\\xe5\\xad\\xa6\\xe7\\xbf\\x92\\xe3\\x81\\xae\\xe5\\xa0\\xb1\\xe9\\x85\\xac\\xe3\\x81\\xae\\xe5\\x85\\x83\\xe3\\x81\\xab\\xe3\\x81\\x99\\xe3\\x82\\x8b\\xe3\\x80\\x82\n"
  "\n"
  "std_msgs/Header header\n"
  "\n"
  "# \\xe3\\x82\\xb8\\xe3\\x83\\xa3\\xe3\\x83\\x83\\xe3\\x82\\xaf\\xe3\\x83\\x9c\\xe3\\x83\\xbc\\xe3\\x83\\xab\\xe3\\x81\\x8c\\xe8\\xa6\\x8b\\xe3\\x81\\xa4\\xe3\\x81\\x8b\\xe3\\x81\\xa3\\xe3\\x81\\xa6\\xe3\\x81\\x84\\xe3\\x82\\x8b\\xe3\\x81\\x8b (false \\xe3\\x81\\xae\\xe3\\x81\\xa8\\xe3\\x81\\x8d\\xe3\\x81\\xaf\\xe4\\xbb\\xa5\\xe4\\xb8\\x8b\\xe3\\x81\\xae\\xe5\\x80\\xa4\\xe3\\x81\\xaf\\xe7\\x84\\xa1\\xe5\\x8a\\xb9)\n"
  "bool jack_found\n"
  "geometry_msgs/Point jack_position\n"
  "\n"
  "# \\xe3\\x82\\xb8\\xe3\\x83\\xa3\\xe3\\x83\\x83\\xe3\\x82\\xaf\\xe4\\xbb\\xa5\\xe5\\xa4\\x96\\xe3\\x81\\xae\\xe3\\x83\\x9c\\xe3\\x83\\xbc\\xe3\\x83\\xab\\xe3\\x81\\xa8\\xe3\\x80\\x81\\xe3\\x81\\x9d\\xe3\\x82\\x8c\\xe3\\x81\\x9e\\xe3\\x82\\x8c\\xe3\\x81\\xae\\xe3\\x82\\xb8\\xe3\\x83\\xa3\\xe3\\x83\\x83\\xe3\\x82\\xaf\\xe3\\x81\\xbe\\xe3\\x81\\xa7\\xe3\\x81\\xae\\xe6\\xb0\\xb4\\xe5\\xb9\\xb3\\xe8\\xb7\\x9d\\xe9\\x9b\\xa2 [m] (\\xe5\\x90\\x8c\\xe3\\x81\\x98\\xe9\\xa0\\x86\\xe7\\x95\\xaa)\n"
  "Ball[] balls\n"
  "float32[] distances\n"
  "\n"
  "# \\xe3\\x82\\xb8\\xe3\\x83\\xa3\\xe3\\x83\\x83\\xe3\\x82\\xaf\\xe3\\x81\\xab\\xe4\\xb8\\x80\\xe7\\x95\\xaa\\xe8\\xbf\\x91\\xe3\\x81\\x84\\xe3\\x83\\x9c\\xe3\\x83\\xbc\\xe3\\x83\\xab\\xe3\\x81\\xae\\xe7\\xa8\\xae\\xe9\\xa1\\x9e (Ball.TYPE_*)\n"
  "uint8 closest_type";

static char msg_encoding[] = "msg";

// Define all individual source functions

const rosidl_runtime_c__type_description__TypeSource *
boccia_interfaces__msg__Score__get_individual_type_description_source(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static const rosidl_runtime_c__type_description__TypeSource source = {
    {boccia_interfaces__msg__Score__TYPE_NAME, 27, 27},
    {msg_encoding, 3, 3},
    {toplevel_type_raw_source, 323, 323},
  };
  return &source;
}

const rosidl_runtime_c__type_description__TypeSource__Sequence *
boccia_interfaces__msg__Score__get_type_description_sources(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_runtime_c__type_description__TypeSource sources[5];
  static const rosidl_runtime_c__type_description__TypeSource__Sequence source_sequence = {sources, 5, 5};
  static bool constructed = false;
  if (!constructed) {
    sources[0] = *boccia_interfaces__msg__Score__get_individual_type_description_source(NULL),
    sources[1] = *boccia_interfaces__msg__Ball__get_individual_type_description_source(NULL);
    sources[2] = *builtin_interfaces__msg__Time__get_individual_type_description_source(NULL);
    sources[3] = *geometry_msgs__msg__Point__get_individual_type_description_source(NULL);
    sources[4] = *std_msgs__msg__Header__get_individual_type_description_source(NULL);
    constructed = true;
  }
  return &source_sequence;
}
