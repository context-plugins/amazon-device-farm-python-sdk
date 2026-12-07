from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Platform(str, Enum):
    """The device's platform. Allowed values include: ANDROID IOS"""

    ANDROID = "ANDROID"
    IOS = "IOS"

    __str__ = str.__str__


PlatformOrStr: TypeAlias = Annotated[Platform | str, open_enum_validator(Platform)]
