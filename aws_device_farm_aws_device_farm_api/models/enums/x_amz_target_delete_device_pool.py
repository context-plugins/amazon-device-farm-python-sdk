from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDevicePool(str, Enum):
    DEVICE_FARM_20150623_DELETE_DEVICE_POOL = "DeviceFarm_20150623.DeleteDevicePool"

    __str__ = str.__str__


XAmzTargetDeleteDevicePoolOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDevicePool | str, open_enum_validator(XAmzTargetDeleteDevicePool)
]
