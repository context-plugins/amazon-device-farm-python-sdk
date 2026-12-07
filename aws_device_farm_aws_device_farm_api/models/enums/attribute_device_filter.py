from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeDeviceFilter(str, Enum):
    """The aspect of a device such as platform or model used as the selection criteria in a device filter. The supported
    operators for each attribute are provided in the following list. ARN The Amazon Resource Name (ARN) of the device
    (for example, arn:aws:devicefarm:us-west-2::device:12345Example). Supported operators: EQUALS, IN, NOT_IN PLATFORM
    The device platform. Valid values are ANDROID or IOS. Supported operators: EQUALS OS_VERSION The operating system
    version (for example, 10.3.2). Supported operators: EQUALS, GREATER_THAN, GREATER_THAN_OR_EQUALS, IN, LESS_THAN,
    LESS_THAN_OR_EQUALS, NOT_IN MO"""

    ARN = "ARN"
    PLATFORM = "PLATFORM"
    OS_VERSION = "OS_VERSION"
    MODEL = "MODEL"
    AVAILABILITY = "AVAILABILITY"
    FORM_FACTOR = "FORM_FACTOR"
    MANUFACTURER = "MANUFACTURER"
    REMOTE_ACCESS_ENABLED = "REMOTE_ACCESS_ENABLED"
    REMOTE_DEBUG_ENABLED = "REMOTE_DEBUG_ENABLED"
    INSTANCE_ARN = "INSTANCE_ARN"
    INSTANCE_LABELS = "INSTANCE_LABELS"
    FLEET_TYPE = "FLEET_TYPE"

    __str__ = str.__str__


AttributeDeviceFilterOrStr: TypeAlias = Annotated[
    AttributeDeviceFilter | str, open_enum_validator(AttributeDeviceFilter)
]
