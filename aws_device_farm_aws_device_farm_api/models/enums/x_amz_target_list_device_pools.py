from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDevicePools(str, Enum):
    DEVICE_FARM_20150623_LIST_DEVICE_POOLS = "DeviceFarm_20150623.ListDevicePools"

    __str__ = str.__str__


XAmzTargetListDevicePoolsOrStr: TypeAlias = Annotated[
    XAmzTargetListDevicePools | str, open_enum_validator(XAmzTargetListDevicePools)
]
