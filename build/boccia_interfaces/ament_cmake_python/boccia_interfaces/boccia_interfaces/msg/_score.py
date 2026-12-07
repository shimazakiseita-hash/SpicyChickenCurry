# generated from rosidl_generator_py/resource/_idl.py.em
# with input from boccia_interfaces:msg/Score.idl
# generated code does not contain a copyright notice

from __future__ import annotations

import collections.abc
import os
import typing

import rosidl_pycommon.interface_base_classes

if typing.TYPE_CHECKING:
    from ctypes import Structure

    class PyCapsule(Structure):
        pass  # don't need to define the full structure


# This is being done at the module level and not on the instance level to avoid looking
# for the same variable multiple times on each instance. This variable is not supposed to
# change during runtime so it makes sense to only look for it once.
ros_python_check_fields = os.getenv('ROS_PYTHON_CHECK_FIELDS', default='')


if typing.TYPE_CHECKING:
    import boccia_interfaces.msg  # noqa: E402, I100, I201, I300
    import geometry_msgs.msg  # noqa: E402, I100, I201, I300
    import std_msgs.msg  # noqa: E402, I100, I201, I300


# Import statements for member types

# Member 'distances'
import array  # noqa: E402, I100

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_Score(rosidl_pycommon.interface_base_classes.MessageTypeSupportMeta):
    """Metaclass of message 'Score'."""

    _CREATE_ROS_MESSAGE: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _CONVERT_FROM_PY: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _CONVERT_TO_PY: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _DESTROY_ROS_MESSAGE: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _TYPE_SUPPORT: typing.ClassVar[typing.Optional[PyCapsule]] = None

    class ScoreConstants(typing.TypedDict):
        pass

    __constants: ScoreConstants = {
    }

    @classmethod
    def __import_type_support__(cls) -> None:
        try:
            from rosidl_generator_py import import_type_support  # type: ignore[attr-defined]
            module = import_type_support('boccia_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'boccia_interfaces.msg.Score')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__score
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__score
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__score
            cls._TYPE_SUPPORT = module.type_support_msg__msg__score
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__score

            from boccia_interfaces.msg import Ball
            if Ball._TYPE_SUPPORT is None:
                Ball.__import_type_support__()

            from geometry_msgs.msg import Point
            if Point._TYPE_SUPPORT is None:
                Point.__import_type_support__()

            from std_msgs.msg import Header
            if Header._TYPE_SUPPORT is None:
                Header.__import_type_support__()

    @classmethod
    def __prepare__(metacls, name: str, bases: tuple[type[typing.Any], ...], /, **kwds: typing.Any) -> collections.abc.MutableMapping[str, object]:
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class Score(rosidl_pycommon.interface_base_classes.BaseMessage, metaclass=Metaclass_Score):
    """Message class 'Score'."""

    __slots__ = [
        '_header',
        '_jack_found',
        '_jack_position',
        '_balls',
        '_distances',
        '_closest_type',
        '_check_fields',
    ]

    _fields_and_field_types: dict[str, str] = {
        'header': 'std_msgs/Header',
        'jack_found': 'boolean',
        'jack_position': 'geometry_msgs/Point',
        'balls': 'sequence<boccia_interfaces/Ball>',
        'distances': 'sequence<float>',
        'closest_type': 'uint8',
    }

    # This attribute is used to store an rosidl_parser.definition variable
    # related to the data type of each of the components the message.
    SLOT_TYPES: tuple[rosidl_parser.definition.AbstractType, ...] = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Point'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.NamespacedType(['boccia_interfaces', 'msg'], 'Ball')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('float')),  # noqa: E501
        rosidl_parser.definition.BasicType('uint8'),  # noqa: E501
    )

    def __init__(self, *,
                 header: typing.Optional[std_msgs.msg.Header] = None,  # noqa: E501
                 jack_found: typing.Optional[bool] = None,  # noqa: E501
                 jack_position: typing.Optional[geometry_msgs.msg.Point] = None,  # noqa: E501
                 balls: typing.Optional[collections.abc.Sequence[boccia_interfaces.msg.Ball]] = None,  # noqa: E501
                 distances: typing.Optional[collections.abc.Sequence[float]] = None,  # noqa: E501
                 closest_type: typing.Optional[int] = None,  # noqa: E501
                 check_fields: typing.Optional[bool] = None) -> None:
        if check_fields is not None:
            self._check_fields = check_fields
        else:
            self._check_fields = ros_python_check_fields == '1'
        from std_msgs.msg import Header
        self.header = header if header is not None else Header()
        self.jack_found = jack_found if jack_found is not None else bool()
        from geometry_msgs.msg import Point
        self.jack_position = jack_position if jack_position is not None else Point()
        self.balls = balls if balls is not None else []
        self.distances = distances if distances is not None else array.array('f', [])
        self.closest_type = closest_type if closest_type is not None else int()

    def __repr__(self) -> str:
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args: list[str] = []
        for s, t in zip(self.get_fields_and_field_types().keys(), self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    from rosidl_buffer import Buffer as _RosidlBuffer
                    if not isinstance(field, _RosidlBuffer):
                        if self._check_fields:
                            assert fieldstr.startswith('array(')
                        prefix = "array('X', "
                        suffix = ')'
                        fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Score):
            return False
        if self.header != other.header:
            return False
        if self.jack_found != other.jack_found:
            return False
        if self.jack_position != other.jack_position:
            return False
        if self.balls != other.balls:
            return False
        if self.distances != other.distances:
            return False
        if self.closest_type != other.closest_type:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls) -> dict[str, str]:
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def header(self) -> std_msgs.msg.Header:
        """Message field 'header'."""
        return self._header

    @header.setter
    def header(self, value: std_msgs.msg.Header) -> None:
        from std_msgs.msg import Header

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, Header), \
                    "The 'header' field must be a sub message of type 'Header'"

        self._header = value

    @builtins.property
    def jack_found(self) -> bool:
        """Message field 'jack_found'."""
        return self._jack_found

    @jack_found.setter
    def jack_found(self, value: bool) -> None:

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, bool), \
                    "The 'jack_found' field must be of type 'bool'"

        self._jack_found = value

    @builtins.property
    def jack_position(self) -> geometry_msgs.msg.Point:
        """Message field 'jack_position'."""
        return self._jack_position

    @jack_position.setter
    def jack_position(self, value: geometry_msgs.msg.Point) -> None:
        from geometry_msgs.msg import Point

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, Point), \
                    "The 'jack_position' field must be a sub message of type 'Point'"

        self._jack_position = value

    @builtins.property
    def balls(self) -> typing.Annotated[typing.Any, list[boccia_interfaces.msg.Ball]]:   # typing.Annotated can be remove after mypy 1.16+ see mypy#3004
        """Message field 'balls'."""
        return self._balls

    @balls.setter
    def balls(self, value: collections.abc.Sequence[boccia_interfaces.msg.Ball]) -> None:
        if isinstance(value, collections.abc.Set):
            import warnings
            warnings.warn(
                'Using set or subclass of set is deprecated,'
                ' please use a subclass of collections.abc.Sequence like list',
                DeprecationWarning)
        from boccia_interfaces.msg import Ball

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    ((isinstance(value, collections.abc.Sequence) or
                     isinstance(value, collections.abc.Set)) and
                     not isinstance(value, str) and
                     not isinstance(value, collections.UserString) and
                     all(isinstance(v, Ball) for v in value) and
                     True), \
                    "The 'balls' field must be sequence and each value of type 'Ball'"

        if isinstance(value, list):
            self._balls = value
            return
        self._balls = list(value)

    @builtins.property
    def distances(self) -> typing.Annotated[typing.Any, array.array[float]]:   # typing.Annotated can be remove after mypy 1.16+ see mypy#3004
        """Message field 'distances'."""
        return self._distances

    @distances.setter
    def distances(self, value: collections.abc.Sequence[float]) -> None:
        if isinstance(value, collections.abc.Set):
            import warnings
            warnings.warn(
                'Using set or subclass of set is deprecated,'
                ' please use a subclass of collections.abc.Sequence like list',
                DeprecationWarning)

        if self._check_fields:
            if isinstance(value, array.array):
                assert value.typecode == 'f', \
                    "The 'distances' array.array() must have the type code of 'f'"
            else:
                assert \
                    ((isinstance(value, collections.abc.Sequence) or
                     isinstance(value, collections.abc.Set)) and
                     not isinstance(value, str) and
                     not isinstance(value, collections.UserString) and
                     all(isinstance(v, float) for v in value) and
                     all(not (val < -3.402823466e+38 or val > 3.402823466e+38) or math.isinf(val) for val in value)), \
                    "The 'distances' field must be sequence and each value of type 'float' and each float in [-340282346600000016151267322115014000640.000000, 340282346600000016151267322115014000640.000000]"

        if isinstance(value, array.array):
            self._distances = value
            return
        # type ignore below fixed in mypy 1.17+ see mypy#19421
        self._distances = array.array('f', value)  # type: ignore[assignment]

    @builtins.property
    def closest_type(self) -> int:
        """Message field 'closest_type'."""
        return self._closest_type

    @closest_type.setter
    def closest_type(self, value: int) -> None:

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, int), \
                    "The 'closest_type' field must be of type 'int'"
                assert value >= 0 and value < 256, \
                    "The 'closest_type' field must be an unsigned integer in [0, 255]"

        self._closest_type = value
