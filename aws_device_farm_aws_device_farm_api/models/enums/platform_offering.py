from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformOffering(str, Enum):
    """The platform of the device (for example, ANDROID or IOS)."""

    ANDROID = "ANDROID"
    IOS = "IOS"

    __str__ = str.__str__


PlatformOfferingOrStr: TypeAlias = Annotated[PlatformOffering | str, open_enum_validator(PlatformOffering)]
