// generated from rosidl_generator_c/resource/idl__description.c.em
// with input from boccia_interfaces:msg/Ball.idl
// generated code does not contain a copyright notice

#include "boccia_interfaces/msg/detail/ball__functions.h"

ROSIDL_GENERATOR_C_PUBLIC_boccia_interfaces
const rosidl_type_hash_t *
boccia_interfaces__msg__Ball__get_type_hash(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_type_hash_t hash = {1, {
      0x32, 0xf0, 0x6a, 0x80, 0xbc, 0x45, 0x37, 0x55,
      0xca, 0xea, 0x90, 0x0c, 0xa0, 0x6b, 0xb6, 0xb5,
      0x36, 0x75, 0xa6, 0xf8, 0x45, 0xbe, 0x77, 0x8f,
      0x56, 0xd4, 0x87, 0x17, 0x41, 0x02, 0x24, 0x43,
    }};
  return &hash;
}

#include <assert.h>
#include <string.h>

// Include directives for referenced types
#include "geometry_msgs/msg/detail/point__functions.h"

// Hashes for external referenced types
#ifndef NDEBUG
static const rosidl_type_hash_t geometry_msgs__msg__Point__EXPECTED_HASH = {1, {
    0x69, 0x63, 0x08, 0x48, 0x42, 0xa9, 0xb0, 0x44,
    0x94, 0xd6, 0xb2, 0x94, 0x1d, 0x11, 0x44, 0x47,
    0x08, 0xd8, 0x92, 0xda, 0x2f, 0x4b, 0x09, 0x84,
    0x3b, 0x9c, 0x43, 0xf4, 0x2a, 0x7f, 0x68, 0x81,
  }};
#endif

static char boccia_interfaces__msg__Ball__TYPE_NAME[] = "boccia_interfaces/msg/Ball";
static char geometry_msgs__msg__Point__TYPE_NAME[] = "geometry_msgs/msg/Point";

// Define type names, field names, and default values
static char boccia_interfaces__msg__Ball__FIELD_NAME__type[] = "type";
static char boccia_interfaces__msg__Ball__FIELD_NAME__id[] = "id";
static char boccia_interfaces__msg__Ball__FIELD_NAME__position[] = "position";
static char boccia_interfaces__msg__Ball__FIELD_NAME__diameter[] = "diameter";
static char boccia_interfaces__msg__Ball__FIELD_NAME__confidence[] = "confidence";

static rosidl_runtime_c__type_description__Field boccia_interfaces__msg__Ball__FIELDS[] = {
  {
    {boccia_interfaces__msg__Ball__FIELD_NAME__type, 4, 4},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_UINT8,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {boccia_interfaces__msg__Ball__FIELD_NAME__id, 2, 2},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_UINT32,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {boccia_interfaces__msg__Ball__FIELD_NAME__position, 8, 8},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_NESTED_TYPE,
      0,
      0,
      {geometry_msgs__msg__Point__TYPE_NAME, 23, 23},
    },
    {NULL, 0, 0},
  },
  {
    {boccia_interfaces__msg__Ball__FIELD_NAME__diameter, 8, 8},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {boccia_interfaces__msg__Ball__FIELD_NAME__confidence, 10, 10},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
};

static rosidl_runtime_c__type_description__IndividualTypeDescription boccia_interfaces__msg__Ball__REFERENCED_TYPE_DESCRIPTIONS[] = {
  {
    {geometry_msgs__msg__Point__TYPE_NAME, 23, 23},
    {NULL, 0, 0},
  },
};

const rosidl_runtime_c__type_description__TypeDescription *
boccia_interfaces__msg__Ball__get_type_description(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static bool constructed = false;
  static const rosidl_runtime_c__type_description__TypeDescription description = {
    {
      {boccia_interfaces__msg__Ball__TYPE_NAME, 26, 26},
      {boccia_interfaces__msg__Ball__FIELDS, 5, 5},
    },
    {boccia_interfaces__msg__Ball__REFERENCED_TYPE_DESCRIPTIONS, 1, 1},
  };
  if (!constructed) {
    assert(0 == memcmp(&geometry_msgs__msg__Point__EXPECTED_HASH, geometry_msgs__msg__Point__get_type_hash(NULL), sizeof(rosidl_type_hash_t)));
    description.referenced_type_descriptions.data[0].fields = geometry_msgs__msg__Point__get_type_description(NULL)->type_description.fields;
    constructed = true;
  }
  return &description;
}

static char toplevel_type_raw_source[] =
  "# \\xe6\\xa4\\x9c\\xe5\\x87\\xba\\xe3\\x81\\x95\\xe3\\x82\\x8c\\xe3\\x81\\x9f\\xe3\\x83\\x9c\\xe3\\x83\\xbc\\xe3\\x83\\xab 1 \\xe5\\x80\\x8b\n"
  "#\n"
  "# \\xe7\\xa8\\xae\\xe9\\xa1\\x9e\\xe3\\x81\\xaf\\xe3\\x80\\x8c\\xe8\\x89\\xb2\\xe3\\x80\\x8d\\xe3\\x81\\xa7\\xe8\\xa1\\xa8\\xe3\\x81\\x99\\xe3\\x80\\x82\\xe3\\x81\\xa9\\xe3\\x81\\xa1\\xe3\\x82\\x89\\xe3\\x81\\xae\\xe8\\x89\\xb2\\xe3\\x81\\x8c\\xe8\\x87\\xaa\\xe5\\x88\\x86\\xe3\\x81\\xae\\xe3\\x83\\x81\\xe3\\x83\\xbc\\xe3\\x83\\xa0\\xe3\\x81\\x8b\\xe3\\x81\\xaf boccia_game \\xe5\\x81\\xb4\\xe3\\x81\\xa7\\xe6\\xb1\\xba\\xe3\\x82\\x81\\xe3\\x82\\x8b\n"
  "# (court.yaml \\xe3\\x81\\xae team_color)\\xe3\\x80\\x82\\xe6\\xae\\xb5\\xe9\\x9a\\x8e 2 \\xe4\\xbb\\xa5\\xe9\\x99\\x8d\\xe3\\x81\\xa7\\xe7\\x9b\\xb8\\xe6\\x89\\x8b\\xe3\\x83\\x81\\xe3\\x83\\xbc\\xe3\\x83\\xa0\\xe3\\x82\\x92\\xe5\\x85\\xa5\\xe3\\x82\\x8c\\xe3\\x82\\x8b\\xe3\\x81\\xa8\\xe3\\x81\\x8d\\xe3\\x82\\x82\\xe3\\x81\\x93\\xe3\\x81\\xae\\xe3\\x81\\xbe\\xe3\\x81\\xbe\\xe4\\xbd\\xbf\\xe3\\x81\\x88\\xe3\\x82\\x8b\\xe3\\x80\\x82\n"
  "\n"
  "uint8 TYPE_UNKNOWN = 0\n"
  "uint8 TYPE_JACK = 1   # \\xe3\\x82\\xb8\\xe3\\x83\\xa3\\xe3\\x83\\x83\\xe3\\x82\\xaf\\xe3\\x83\\x9c\\xe3\\x83\\xbc\\xe3\\x83\\xab (\\xe7\\x99\\xbd)\n"
  "uint8 TYPE_RED = 2    # \\xe8\\xb5\\xa4\\xe3\\x83\\x81\\xe3\\x83\\xbc\\xe3\\x83\\xa0\\xe3\\x81\\xae\\xe3\\x83\\x9c\\xe3\\x83\\xbc\\xe3\\x83\\xab\n"
  "uint8 TYPE_BLUE = 3   # \\xe9\\x9d\\x92\\xe3\\x83\\x81\\xe3\\x83\\xbc\\xe3\\x83\\xa0\\xe3\\x81\\xae\\xe3\\x83\\x9c\\xe3\\x83\\xbc\\xe3\\x83\\xab\n"
  "\n"
  "uint8 type\n"
  "\n"
  "# \\xe8\\xbf\\xbd\\xe8\\xb7\\xa1\\xe7\\x94\\xa8\\xe3\\x81\\xae\\xe7\\x95\\xaa\\xe5\\x8f\\xb7\\xe3\\x80\\x82\\xe3\\x83\\x95\\xe3\\x83\\xac\\xe3\\x83\\xbc\\xe3\\x83\\xa0\\xe3\\x82\\x92\\xe3\\x81\\xbe\\xe3\\x81\\x9f\\xe3\\x81\\x84\\xe3\\x81\\xa7\\xe5\\x90\\x8c\\xe3\\x81\\x98\\xe3\\x83\\x9c\\xe3\\x83\\xbc\\xe3\\x83\\xab\\xe3\\x81\\xaa\\xe3\\x82\\x89\\xe5\\x90\\x8c\\xe3\\x81\\x98\\xe7\\x95\\xaa\\xe5\\x8f\\xb7\\xe3\\x81\\xab\\xe3\\x81\\x99\\xe3\\x82\\x8b (\\xe8\\xbf\\xbd\\xe8\\xb7\\xa1\\xe3\\x81\\x97\\xe3\\x81\\xaa\\xe3\\x81\\x84\\xe5\\xa0\\xb4\\xe5\\x90\\x88\\xe3\\x81\\xaf 0)\n"
  "uint32 id\n"
  "\n"
  "# \\xe3\\x83\\x9c\\xe3\\x83\\xbc\\xe3\\x83\\xab\\xe3\\x81\\xae\\xe4\\xb8\\xad\\xe5\\xbf\\x83\\xe4\\xbd\\x8d\\xe7\\xbd\\xae [m]\\xe3\\x80\\x82\\xe5\\xba\\xa7\\xe6\\xa8\\x99\\xe7\\xb3\\xbb\\xe3\\x81\\xaf BallArray \\xe3\\x81\\xae header.frame_id (\\xe9\\x80\\x9a\\xe5\\xb8\\xb8\\xe3\\x81\\xaf base_link)\n"
  "geometry_msgs/Point position\n"
  "\n"
  "# \\xe6\\x8e\\xa8\\xe5\\xae\\x9a\\xe3\\x81\\x97\\xe3\\x81\\x9f\\xe7\\x9b\\xb4\\xe5\\xbe\\x84 [m] (\\xe5\\x88\\x86\\xe3\\x81\\x8b\\xe3\\x82\\x89\\xe3\\x81\\xaa\\xe3\\x81\\x91\\xe3\\x82\\x8c\\xe3\\x81\\xb0 0)\n"
  "float32 diameter\n"
  "\n"
  "# \\xe6\\xa4\\x9c\\xe5\\x87\\xba\\xe3\\x81\\xae\\xe7\\xa2\\xba\\xe3\\x81\\x8b\\xe3\\x82\\x89\\xe3\\x81\\x97\\xe3\\x81\\x95 0.0\\xe3\\x80\\x9c1.0\n"
  "float32 confidence";

static char msg_encoding[] = "msg";

// Define all individual source functions

const rosidl_runtime_c__type_description__TypeSource *
boccia_interfaces__msg__Ball__get_individual_type_description_source(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static const rosidl_runtime_c__type_description__TypeSource source = {
    {boccia_interfaces__msg__Ball__TYPE_NAME, 26, 26},
    {msg_encoding, 3, 3},
    {toplevel_type_raw_source, 490, 490},
  };
  return &source;
}

const rosidl_runtime_c__type_description__TypeSource__Sequence *
boccia_interfaces__msg__Ball__get_type_description_sources(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_runtime_c__type_description__TypeSource sources[2];
  static const rosidl_runtime_c__type_description__TypeSource__Sequence source_sequence = {sources, 2, 2};
  static bool constructed = false;
  if (!constructed) {
    sources[0] = *boccia_interfaces__msg__Ball__get_individual_type_description_source(NULL),
    sources[1] = *geometry_msgs__msg__Point__get_individual_type_description_source(NULL);
    constructed = true;
  }
  return &source_sequence;
}
