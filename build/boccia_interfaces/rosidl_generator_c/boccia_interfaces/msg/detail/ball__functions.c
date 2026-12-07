// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from boccia_interfaces:msg/Ball.idl
// generated code does not contain a copyright notice
#include "boccia_interfaces/msg/detail/ball__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `position`
#include "geometry_msgs/msg/detail/point__functions.h"

bool
boccia_interfaces__msg__Ball__init(boccia_interfaces__msg__Ball * msg)
{
  if (!msg) {
    return false;
  }
  // type
  // id
  // position
  if (!geometry_msgs__msg__Point__init(&msg->position)) {
    boccia_interfaces__msg__Ball__fini(msg);
    return false;
  }
  // diameter
  // confidence
  return true;
}

void
boccia_interfaces__msg__Ball__fini(boccia_interfaces__msg__Ball * msg)
{
  if (!msg) {
    return;
  }
  // type
  // id
  // position
  geometry_msgs__msg__Point__fini(&msg->position);
  // diameter
  // confidence
}

bool
boccia_interfaces__msg__Ball__are_equal(const boccia_interfaces__msg__Ball * lhs, const boccia_interfaces__msg__Ball * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // type
  if (lhs->type != rhs->type) {
    return false;
  }
  // id
  if (lhs->id != rhs->id) {
    return false;
  }
  // position
  if (!geometry_msgs__msg__Point__are_equal(
      &(lhs->position), &(rhs->position)))
  {
    return false;
  }
  // diameter
  if (lhs->diameter != rhs->diameter) {
    return false;
  }
  // confidence
  if (lhs->confidence != rhs->confidence) {
    return false;
  }
  return true;
}

bool
boccia_interfaces__msg__Ball__copy(
  const boccia_interfaces__msg__Ball * input,
  boccia_interfaces__msg__Ball * output)
{
  if (!input || !output) {
    return false;
  }
  // type
  output->type = input->type;
  // id
  output->id = input->id;
  // position
  if (!geometry_msgs__msg__Point__copy(
      &(input->position), &(output->position)))
  {
    return false;
  }
  // diameter
  output->diameter = input->diameter;
  // confidence
  output->confidence = input->confidence;
  return true;
}

boccia_interfaces__msg__Ball *
boccia_interfaces__msg__Ball__create(void)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  boccia_interfaces__msg__Ball * msg = (boccia_interfaces__msg__Ball *)allocator.allocate(sizeof(boccia_interfaces__msg__Ball), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(boccia_interfaces__msg__Ball));
  bool success = boccia_interfaces__msg__Ball__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
boccia_interfaces__msg__Ball__destroy(boccia_interfaces__msg__Ball * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    boccia_interfaces__msg__Ball__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
boccia_interfaces__msg__Ball__Sequence__init(boccia_interfaces__msg__Ball__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  boccia_interfaces__msg__Ball * data = NULL;

  if (size) {
    if (size > SIZE_MAX / sizeof(boccia_interfaces__msg__Ball)) {
      return false;
    }
    data = (boccia_interfaces__msg__Ball *)allocator.zero_allocate(size, sizeof(boccia_interfaces__msg__Ball), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = boccia_interfaces__msg__Ball__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        boccia_interfaces__msg__Ball__fini(&data[i - 1]);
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
boccia_interfaces__msg__Ball__Sequence__fini(boccia_interfaces__msg__Ball__Sequence * array)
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
      boccia_interfaces__msg__Ball__fini(&array->data[i]);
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

boccia_interfaces__msg__Ball__Sequence *
boccia_interfaces__msg__Ball__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  boccia_interfaces__msg__Ball__Sequence * array = (boccia_interfaces__msg__Ball__Sequence *)allocator.allocate(sizeof(boccia_interfaces__msg__Ball__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = boccia_interfaces__msg__Ball__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
boccia_interfaces__msg__Ball__Sequence__destroy(boccia_interfaces__msg__Ball__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    boccia_interfaces__msg__Ball__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
boccia_interfaces__msg__Ball__Sequence__are_equal(const boccia_interfaces__msg__Ball__Sequence * lhs, const boccia_interfaces__msg__Ball__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!boccia_interfaces__msg__Ball__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
boccia_interfaces__msg__Ball__Sequence__copy(
  const boccia_interfaces__msg__Ball__Sequence * input,
  boccia_interfaces__msg__Ball__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    if (input->size > SIZE_MAX / sizeof(boccia_interfaces__msg__Ball)) {
      return false;
    }
    const size_t allocation_size =
      input->size * sizeof(boccia_interfaces__msg__Ball);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    boccia_interfaces__msg__Ball * data =
      (boccia_interfaces__msg__Ball *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!boccia_interfaces__msg__Ball__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          boccia_interfaces__msg__Ball__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!boccia_interfaces__msg__Ball__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
