from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDeviceInstance(str, Enum):
    DEVICE_FARM_20150623_UPDATE_DEVICE_INSTANCE = "DeviceFarm_20150623.UpdateDeviceInstance"

    __str__ = str.__str__


XAmzTargetUpdateDeviceInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDeviceInstance | str, open_enum_validator(XAmzTargetUpdateDeviceInstance)
]
