from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeviceInstance(str, Enum):
    """The status of the device instance. Valid values are listed here."""

    IN_USE = "IN_USE"
    PREPARING = "PREPARING"
    AVAILABLE = "AVAILABLE"
    NOT_AVAILABLE = "NOT_AVAILABLE"

    __str__ = str.__str__


StatusDeviceInstanceOrStr: TypeAlias = Annotated[StatusDeviceInstance | str, open_enum_validator(StatusDeviceInstance)]
