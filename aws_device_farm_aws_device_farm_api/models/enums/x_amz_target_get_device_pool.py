from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDevicePool(str, Enum):
    DEVICE_FARM_20150623_GET_DEVICE_POOL = "DeviceFarm_20150623.GetDevicePool"

    __str__ = str.__str__


XAmzTargetGetDevicePoolOrStr: TypeAlias = Annotated[
    XAmzTargetGetDevicePool | str, open_enum_validator(XAmzTargetGetDevicePool)
]
