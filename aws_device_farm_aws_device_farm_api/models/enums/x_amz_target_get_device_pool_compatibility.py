from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDevicePoolCompatibility(str, Enum):
    DEVICE_FARM_20150623_GET_DEVICE_POOL_COMPATIBILITY = "DeviceFarm_20150623.GetDevicePoolCompatibility"

    __str__ = str.__str__


XAmzTargetGetDevicePoolCompatibilityOrStr: TypeAlias = Annotated[
    XAmzTargetGetDevicePoolCompatibility | str, open_enum_validator(XAmzTargetGetDevicePoolCompatibility)
]
