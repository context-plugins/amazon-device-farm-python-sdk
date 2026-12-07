from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeIncompatibilityMessage(str, Enum):
    """The type of incompatibility. Allowed values include: ARN FORM_FACTOR (for example, phone or tablet) MANUFACTURER
    PLATFORM (for example, Android or iOS) REMOTE_ACCESS_ENABLED APPIUM_VERSION"""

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


TypeIncompatibilityMessageOrStr: TypeAlias = Annotated[
    TypeIncompatibilityMessage | str, open_enum_validator(TypeIncompatibilityMessage)
]
