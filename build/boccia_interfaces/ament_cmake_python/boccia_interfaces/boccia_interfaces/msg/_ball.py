# generated from rosidl_generator_py/resource/_idl.py.em
# with input from boccia_interfaces:msg/Ball.idl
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
    import geometry_msgs.msg  # noqa: E402, I100, I201, I300


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_Ball(rosidl_pycommon.interface_base_classes.MessageTypeSupportMeta):
    """Metaclass of message 'Ball'."""

    _CREATE_ROS_MESSAGE: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _CONVERT_FROM_PY: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _CONVERT_TO_PY: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _DESTROY_ROS_MESSAGE: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _TYPE_SUPPORT: typing.ClassVar[typing.Optional[PyCapsule]] = None

    class BallConstants(typing.TypedDict):
        TYPE_UNKNOWN: typing.Literal[0]
        TYPE_JACK: typing.Literal[1]
        TYPE_RED: typing.Literal[2]
        TYPE_BLUE: typing.Literal[3]

    __constants: BallConstants = {
        'TYPE_UNKNOWN': 0,
        'TYPE_JACK': 1,
        'TYPE_RED': 2,
        'TYPE_BLUE': 3,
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
                'boccia_interfaces.msg.Ball')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__ball
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__ball
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__ball
            cls._TYPE_SUPPORT = module.type_support_msg__msg__ball
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__ball

            from geometry_msgs.msg import Point
            if Point._TYPE_SUPPORT is None:
                Point.__import_type_support__()

    @classmethod
    def __prepare__(metacls, name: str, bases: tuple[type[typing.Any], ...], /, **kwds: typing.Any) -> collections.abc.MutableMapping[str, object]:
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
            'TYPE_UNKNOWN': metacls.__constants['TYPE_UNKNOWN'],
            'TYPE_JACK': metacls.__constants['TYPE_JACK'],
            'TYPE_RED': metacls.__constants['TYPE_RED'],
            'TYPE_BLUE': metacls.__constants['TYPE_BLUE'],
        }

    @property
    def TYPE_UNKNOWN(self) -> typing.Literal[0]:
        """Message constant 'TYPE_UNKNOWN'."""
        return Metaclass_Ball.__constants['TYPE_UNKNOWN']

    @property
    def TYPE_JACK(self) -> typing.Literal[1]:
        """Message constant 'TYPE_JACK'."""
        return Metaclass_Ball.__constants['TYPE_JACK']

    @property
    def TYPE_RED(self) -> typing.Literal[2]:
        """Message constant 'TYPE_RED'."""
        return Metaclass_Ball.__constants['TYPE_RED']

    @property
    def TYPE_BLUE(self) -> typing.Literal[3]:
        """Message constant 'TYPE_BLUE'."""
        return Metaclass_Ball.__constants['TYPE_BLUE']


class Ball(rosidl_pycommon.interface_base_classes.BaseMessage, metaclass=Metaclass_Ball):
    """
    Message class 'Ball'.

    Constants:
      TYPE_UNKNOWN
      TYPE_JACK
      TYPE_RED
      TYPE_BLUE
    """

    __slots__ = [
        '_type',
        '_id',
        '_position',
        '_diameter',
        '_confidence',
        '_check_fields',
    ]

    _fields_and_field_types: dict[str, str] = {
        'type': 'uint8',
        'id': 'uint32',
        'position': 'geometry_msgs/Point',
        'diameter': 'float',
        'confidence': 'float',
    }

    # This attribute is used to store an rosidl_parser.definition variable
    # related to the data type of each of the components the message.
    SLOT_TYPES: tuple[rosidl_parser.definition.AbstractType, ...] = (
        rosidl_parser.definition.BasicType('uint8'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint32'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Point'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
    )

    def __init__(self, *,
                 type: typing.Optional[int] = None,  # noqa: E501, A002
                 id: typing.Optional[int] = None,  # noqa: E501, A002
                 position: typing.Optional[geometry_msgs.msg.Point] = None,  # noqa: E501
                 diameter: typing.Optional[float] = None,  # noqa: E501
                 confidence: typing.Optional[float] = None,  # noqa: E501
                 check_fields: typing.Optional[bool] = None) -> None:
        if check_fields is not None:
            self._check_fields = check_fields
        else:
            self._check_fields = ros_python_check_fields == '1'
        self.type = type if type is not None else int()
        self.id = id if id is not None else int()
        from geometry_msgs.msg import Point
        self.position = position if position is not None else Point()
        self.diameter = diameter if diameter is not None else float()
        self.confidence = confidence if confidence is not None else float()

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
        if not isinstance(other, Ball):
            return False
        if self.type != other.type:
            return False
        if self.id != other.id:
            return False
        if self.position != other.position:
            return False
        if self.diameter != other.diameter:
            return False
        if self.confidence != other.confidence:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls) -> dict[str, str]:
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property  # noqa: A003
    def type(self) -> int:  # noqa: A003
        """Message field 'type'."""
        return self._type

    @type.setter  # noqa: A003
    def type(self, value: int) -> None:  # noqa: A003

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, int), \
                    "The 'type' field must be of type 'int'"
                assert value >= 0 and value < 256, \
                    "The 'type' field must be an unsigned integer in [0, 255]"

        self._type = value

    @builtins.property  # noqa: A003
    def id(self) -> int:  # noqa: A003
        """Message field 'id'."""
        return self._id

    @id.setter  # noqa: A003
    def id(self, value: int) -> None:  # noqa: A003

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, int), \
                    "The 'id' field must be of type 'int'"
                assert value >= 0 and value < 4294967296, \
                    "The 'id' field must be an unsigned integer in [0, 4294967295]"

        self._id = value

    @builtins.property
    def position(self) -> geometry_msgs.msg.Point:
        """Message field 'position'."""
        return self._position

    @position.setter
    def position(self, value: geometry_msgs.msg.Point) -> None:
        from geometry_msgs.msg import Point

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, Point), \
                    "The 'position' field must be a sub message of type 'Point'"

        self._position = value

    @builtins.property
    def diameter(self) -> float:
        """Message field 'diameter'."""
        return self._diameter

    @diameter.setter
    def diameter(self, value: float) -> None:

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, float), \
                    "The 'diameter' field must be of type 'float'"
                assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                    "The 'diameter' field must be a float in [-3.402823466e+38, 3.402823466e+38]"

        self._diameter = value

    @builtins.property
    def confidence(self) -> float:
        """Message field 'confidence'."""
        return self._confidence

    @confidence.setter
    def confidence(self, value: float) -> None:

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, float), \
                    "The 'confidence' field must be of type 'float'"
                assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                    "The 'confidence' field must be a float in [-3.402823466e+38, 3.402823466e+38]"

        self._confidence = value
