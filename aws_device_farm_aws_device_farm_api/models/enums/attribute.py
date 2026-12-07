from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Attribute(str, Enum):
    r"""The rule's stringified attribute. For example, specify the value as "\"abc\"". The supported operators for each
    attribute are provided in the following list. APPIUM_VERSION The Appium version for the test. Supported operators:
    CONTAINS ARN The Amazon Resource Name (ARN) of the device (for example,
    arn:aws:devicefarm:us-west-2::device:12345Example. Supported operators: EQUALS, IN, NOT_IN AVAILABILITY The current
    availability of the device. Valid values are AVAILABLE, HIGHLY_AVAILABLE, BUSY, or TEMPORARY_NOT_AVAILABLE.
    Supported operators: EQUALS FLEET_TYPE The fleet type. Valid values are PUBLI"""

    ARN = "ARN"
    PLATFORM = "PLATFORM"
    FORM_FACTOR = "FORM_FACTOR"
    MANUFACTURER = "MANUFACTURER"
    REMOTE_ACCESS_ENABLED = "REMOTE_ACCESS_ENABLED"
    REMOTE_DEBUG_ENABLED = "REMOTE_DEBUG_ENABLED"
    APPIUM_VERSION = "APPIUM_VERSION"
    INSTANCE_ARN = "INSTANCE_ARN"
    INSTANCE_LABELS = "INSTANCE_LABELS"
    FLEET_TYPE = "FLEET_TYPE"
    OS_VERSION = "OS_VERSION"
    MODEL = "MODEL"
    AVAILABILITY = "AVAILABILITY"

    __str__ = str.__str__


AttributeOrStr: TypeAlias = Annotated[Attribute | str, open_enum_validator(Attribute)]
