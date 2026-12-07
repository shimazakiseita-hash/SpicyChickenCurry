// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from boccia_interfaces:msg/Score.idl
// generated code does not contain a copyright notice
#include "boccia_interfaces/msg/detail/score__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `jack_position`
#include "geometry_msgs/msg/detail/point__functions.h"
// Member `balls`
#include "boccia_interfaces/msg/detail/ball__functions.h"
// Member `distances`
#include "rosidl_runtime_c/primitives_sequence_functions.h"

bool
boccia_interfaces__msg__Score__init(boccia_interfaces__msg__Score * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    boccia_interfaces__msg__Score__fini(msg);
    return false;
  }
  // jack_found
  // jack_position
  if (!geometry_msgs__msg__Point__init(&msg->jack_position)) {
    boccia_interfaces__msg__Score__fini(msg);
    return false;
  }
  // balls
  if (!boccia_interfaces__msg__Ball__Sequence__init(&msg->balls, 0)) {
    boccia_interfaces__msg__Score__fini(msg);
    return false;
  }
  // distances
  if (!rosidl_runtime_c__float__Sequence__init(&msg->distances, 0)) {
    boccia_interfaces__msg__Score__fini(msg);
    return false;
  }
  // closest_type
  return true;
}

void
boccia_interfaces__msg__Score__fini(boccia_interfaces__msg__Score * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // jack_found
  // jack_position
  geometry_msgs__msg__Point__fini(&msg->jack_position);
  // balls
  boccia_interfaces__msg__Ball__Sequence__fini(&msg->balls);
  // distances
  rosidl_runtime_c__float__Sequence__fini(&msg->distances);
  // closest_type
}

bool
boccia_interfaces__msg__Score__are_equal(const boccia_interfaces__msg__Score * lhs, const boccia_interfaces__msg__Score * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__are_equal(
      &(lhs->header), &(rhs->header)))
  {
    return false;
  }
  // jack_found
  if (lhs->jack_found != rhs->jack_found) {
    return false;
  }
  // jack_position
  if (!geometry_msgs__msg__Point__are_equal(
      &(lhs->jack_position), &(rhs->jack_position)))
  {
    return false;
  }
  // balls
  if (!boccia_interfaces__msg__Ball__Sequence__are_equal(
      &(lhs->balls), &(rhs->balls)))
  {
    return false;
  }
  // distances
  if (!rosidl_runtime_c__float__Sequence__are_equal(
      &(lhs->distances), &(rhs->distances)))
  {
    return false;
  }
  // closest_type
  if (lhs->closest_type != rhs->closest_type) {
    return false;
  }
  return true;
}

bool
boccia_interfaces__msg__Score__copy(
  const boccia_interfaces__msg__Score * input,
  boccia_interfaces__msg__Score * output)
{
  if (!input || !output) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__copy(
      &(input->header), &(output->header)))
  {
    return false;
  }
  // jack_found
  output->jack_found = input->jack_found;
  // jack_position
  if (!geometry_msgs__msg__Point__copy(
      &(input->jack_position), &(output->jack_position)))
  {
    return false;
  }
  // balls
  if (!boccia_interfaces__msg__Ball__Sequence__copy(
      &(input->balls), &(output->balls)))
  {
    return false;
  }
  // distances
  if (!rosidl_runtime_c__float__Sequence__copy(
      &(input->distances), &(output->distances)))
  {
    return false;
  }
  // closest_type
  output->closest_type = input->closest_type;
  return true;
}

boccia_interfaces__msg__Score *
boccia_interfaces__msg__Score__create(void)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  boccia_interfaces__msg__Score * msg = (boccia_interfaces__msg__Score *)allocator.allocate(sizeof(boccia_interfaces__msg__Score), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(boccia_interfaces__msg__Score));
  bool success = boccia_interfaces__msg__Score__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
boccia_interfaces__msg__Score__destroy(boccia_interfaces__msg__Score * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    boccia_interfaces__msg__Score__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
boccia_interfaces__msg__Score__Sequence__init(boccia_interfaces__msg__Score__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  boccia_interfaces__msg__Score * data = NULL;

  if (size) {
    if (size > SIZE_MAX / sizeof(boccia_interfaces__msg__Score)) {
      return false;
    }
    data = (boccia_interfaces__msg__Score *)allocator.zero_allocate(size, sizeof(boccia_interfaces__msg__Score), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = boccia_interfaces__msg__Score__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        boccia_interfaces__msg__Score__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
boccia_interfaces__msg__Score__Sequence__fini(boccia_interfaces__msg__Score__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      boccia_interfaces__msg__Score__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

boccia_interfaces__msg__Score__Sequence *
boccia_interfaces__msg__Score__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  boccia_interfaces__msg__Score__Sequence * array = (boccia_interfaces__msg__Score__Sequence *)allocator.allocate(sizeof(boccia_interfaces__msg__Score__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = boccia_interfaces__msg__Score__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
boccia_interfaces__msg__Score__Sequence__destroy(boccia_interfaces__msg__Score__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    boccia_interfaces__msg__Score__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
boccia_interfaces__msg__Score__Sequence__are_equal(const boccia_interfaces__msg__Score__Sequence * lhs, const boccia_interfaces__msg__Score__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!boccia_interfaces__msg__Score__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
boccia_interfaces__msg__Score__Sequence__copy(
  const boccia_interfaces__msg__Score__Sequence * input,
  boccia_interfaces__msg__Score__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    if (input->size > SIZE_MAX / sizeof(boccia_interfaces__msg__Score)) {
      return false;
    }
    const size_t allocation_size =
      input->size * sizeof(boccia_interfaces__msg__Score);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    boccia_interfaces__msg__Score * data =
      (boccia_interfaces__msg__Score *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!boccia_interfaces__msg__Score__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          boccia_interfaces__msg__Score__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!boccia_interfaces__msg__Score__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
