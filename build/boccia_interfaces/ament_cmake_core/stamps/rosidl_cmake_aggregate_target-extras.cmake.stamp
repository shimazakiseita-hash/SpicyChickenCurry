# generated from rosidl_cmake/cmake/rosidl_cmake_aggregate_target-extras.cmake.in

# Create a convenience aggregate target boccia_interfaces::boccia_interfaces
# that links all generated interface targets, so downstream packages can use
# a single modern CMake target name instead of ${boccia_interfaces_TARGETS}.
if(boccia_interfaces_TARGETS AND NOT TARGET boccia_interfaces::boccia_interfaces)
  add_library(boccia_interfaces::boccia_interfaces INTERFACE IMPORTED)
  set_target_properties(boccia_interfaces::boccia_interfaces PROPERTIES
    INTERFACE_LINK_LIBRARIES "${boccia_interfaces_TARGETS}")
endif()
