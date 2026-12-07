from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDevicePool(str, Enum):
    DEVICE_FARM_20150623_UPDATE_DEVICE_POOL = "DeviceFarm_20150623.UpdateDevicePool"

    __str__ = str.__str__


XAmzTargetUpdateDevicePoolOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDevicePool | str, open_enum_validator(XAmzTargetUpdateDevicePool)
]
