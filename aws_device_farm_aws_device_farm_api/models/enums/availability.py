from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Availability(str, Enum):
    """Indicates how likely a device is available for a test run. Currently available in the ListDevices and GetDevice
    API methods."""

    TEMPORARY_NOT_AVAILABLE = "TEMPORARY_NOT_AVAILABLE"
    BUSY = "BUSY"
    AVAILABLE = "AVAILABLE"
    HIGHLY_AVAILABLE = "HIGHLY_AVAILABLE"

    __str__ = str.__str__


AvailabilityOrStr: TypeAlias = Annotated[Availability | str, open_enum_validator(Availability)]
