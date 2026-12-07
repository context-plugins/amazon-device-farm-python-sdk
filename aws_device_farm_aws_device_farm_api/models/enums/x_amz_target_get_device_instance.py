from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDeviceInstance(str, Enum):
    DEVICE_FARM_20150623_GET_DEVICE_INSTANCE = "DeviceFarm_20150623.GetDeviceInstance"

    __str__ = str.__str__


XAmzTargetGetDeviceInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetGetDeviceInstance | str, open_enum_validator(XAmzTargetGetDeviceInstance)
]
