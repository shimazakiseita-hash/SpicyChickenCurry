// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from boccia_interfaces:msg/BallArray.idl
// generated code does not contain a copyright notice
#include "boccia_interfaces/msg/detail/ball_array__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `balls`
#include "boccia_interfaces/msg/detail/ball__functions.h"

bool
boccia_interfaces__msg__BallArray__init(boccia_interfaces__msg__BallArray * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    boccia_interfaces__msg__BallArray__fini(msg);
    return false;
  }
  // balls
  if (!boccia_interfaces__msg__Ball__Sequence__init(&msg->balls, 0)) {
    boccia_interfaces__msg__BallArray__fini(msg);
    return false;
  }
  return true;
}

void
boccia_interfaces__msg__BallArray__fini(boccia_interfaces__msg__BallArray * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // balls
  boccia_interfaces__msg__Ball__Sequence__fini(&msg->balls);
}

bool
boccia_interfaces__msg__BallArray__are_equal(const boccia_interfaces__msg__BallArray * lhs, const boccia_interfaces__msg__BallArray * rhs)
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
  // balls
  if (!boccia_interfaces__msg__Ball__Sequence__are_equal(
      &(lhs->balls), &(rhs->balls)))
  {
    return false;
  }
  return true;
}

bool
boccia_interfaces__msg__BallArray__copy(
  const boccia_interfaces__msg__BallArray * input,
  boccia_interfaces__msg__BallArray * output)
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
  // balls
  if (!boccia_interfaces__msg__Ball__Sequence__copy(
      &(input->balls), &(output->balls)))
  {
    return false;
  }
  return true;
}

boccia_interfaces__msg__BallArray *
boccia_interfaces__msg__BallArray__create(void)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  boccia_interfaces__msg__BallArray * msg = (boccia_interfaces__msg__BallArray *)allocator.allocate(sizeof(boccia_interfaces__msg__BallArray), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(boccia_interfaces__msg__BallArray));
  bool success = boccia_interfaces__msg__BallArray__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
boccia_interfaces__msg__BallArray__destroy(boccia_interfaces__msg__BallArray * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    boccia_interfaces__msg__BallArray__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
boccia_interfaces__msg__BallArray__Sequence__init(boccia_interfaces__msg__BallArray__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  boccia_interfaces__msg__BallArray * data = NULL;

  if (size) {
    if (size > SIZE_MAX / sizeof(boccia_interfaces__msg__BallArray)) {
      return false;
    }
    data = (boccia_interfaces__msg__BallArray *)allocator.zero_allocate(size, sizeof(boccia_interfaces__msg__BallArray), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = boccia_interfaces__msg__BallArray__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        boccia_interfaces__msg__BallArray__fini(&data[i - 1]);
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
boccia_interfaces__msg__BallArray__Sequence__fini(boccia_interfaces__msg__BallArray__Sequence * array)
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
      boccia_interfaces__msg__BallArray__fini(&array->data[i]);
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

boccia_interfaces__msg__BallArray__Sequence *
boccia_interfaces__msg__BallArray__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  boccia_interfaces__msg__BallArray__Sequence * array = (boccia_interfaces__msg__BallArray__Sequence *)allocator.allocate(sizeof(boccia_interfaces__msg__BallArray__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = boccia_interfaces__msg__BallArray__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
boccia_interfaces__msg__BallArray__Sequence__destroy(boccia_interfaces__msg__BallArray__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    boccia_interfaces__msg__BallArray__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
boccia_interfaces__msg__BallArray__Sequence__are_equal(const boccia_interfaces__msg__BallArray__Sequence * lhs, const boccia_interfaces__msg__BallArray__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!boccia_interfaces__msg__BallArray__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
boccia_interfaces__msg__BallArray__Sequence__copy(
  const boccia_interfaces__msg__BallArray__Sequence * input,
  boccia_interfaces__msg__BallArray__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    if (input->size > SIZE_MAX / sizeof(boccia_interfaces__msg__BallArray)) {
      return false;
    }
    const size_t allocation_size =
      input->size * sizeof(boccia_interfaces__msg__BallArray);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    boccia_interfaces__msg__BallArray * data =
      (boccia_interfaces__msg__BallArray *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!boccia_interfaces__msg__BallArray__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          boccia_interfaces__msg__BallArray__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!boccia_interfaces__msg__BallArray__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
