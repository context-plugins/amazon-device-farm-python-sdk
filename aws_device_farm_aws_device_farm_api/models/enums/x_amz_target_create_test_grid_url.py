from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateTestGridUrl(str, Enum):
    DEVICE_FARM_20150623_CREATE_TEST_GRID_URL = "DeviceFarm_20150623.CreateTestGridUrl"

    __str__ = str.__str__


XAmzTargetCreateTestGridUrlOrStr: TypeAlias = Annotated[
    XAmzTargetCreateTestGridUrl | str, open_enum_validator(XAmzTargetCreateTestGridUrl)
]
