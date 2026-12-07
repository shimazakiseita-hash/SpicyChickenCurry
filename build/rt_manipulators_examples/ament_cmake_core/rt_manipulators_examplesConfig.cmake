# generated from ament/cmake/core/templates/nameConfig.cmake.in

# prevent multiple inclusion
if(_rt_manipulators_examples_CONFIG_INCLUDED)
  # ensure to keep the found flag the same
  if(NOT DEFINED rt_manipulators_examples_FOUND)
    # explicitly set it to FALSE, otherwise CMake will set it to TRUE
    set(rt_manipulators_examples_FOUND FALSE)
  elseif(NOT rt_manipulators_examples_FOUND)
    # use separate condition to avoid uninitialized variable warning
    set(rt_manipulators_examples_FOUND FALSE)
  endif()
  return()
endif()
set(_rt_manipulators_examples_CONFIG_INCLUDED TRUE)

# output package information
if(NOT rt_manipulators_examples_FIND_QUIETLY)
  message(STATUS "Found rt_manipulators_examples: 1.1.0 (${rt_manipulators_examples_DIR})")
endif()

# warn when using a deprecated package
if(NOT "" STREQUAL "")
  set(_msg "Package 'rt_manipulators_examples' is deprecated")
  # append custom deprecation text if available
  if(NOT "" STREQUAL "TRUE")
    set(_msg "${_msg} ()")
  endif()
  # optionally quiet the deprecation message
  if(NOT rt_manipulators_examples_DEPRECATED_QUIET)
    message(DEPRECATION "${_msg}")
  endif()
endif()

# flag package as ament-based to distinguish it after being find_package()-ed
set(rt_manipulators_examples_FOUND_AMENT_PACKAGE TRUE)

# include all config extra files
set(_extras "")
foreach(_extra ${_extras})
  include("${rt_manipulators_examples_DIR}/${_extra}")
endforeach()
