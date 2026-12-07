from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTestGridSession(str, Enum):
    DEVICE_FARM_20150623_GET_TEST_GRID_SESSION = "DeviceFarm_20150623.GetTestGridSession"

    __str__ = str.__str__


XAmzTargetGetTestGridSessionOrStr: TypeAlias = Annotated[
    XAmzTargetGetTestGridSession | str, open_enum_validator(XAmzTargetGetTestGridSession)
]
