from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformRun(str, Enum):
    """The run's platform. Allowed values include: ANDROID IOS"""

    ANDROID = "ANDROID"
    IOS = "IOS"

    __str__ = str.__str__


PlatformRunOrStr: TypeAlias = Annotated[PlatformRun | str, open_enum_validator(PlatformRun)]
