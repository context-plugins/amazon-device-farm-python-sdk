from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDevices(str, Enum):
    DEVICE_FARM_20150623_LIST_DEVICES = "DeviceFarm_20150623.ListDevices"

    __str__ = str.__str__


XAmzTargetListDevicesOrStr: TypeAlias = Annotated[
    XAmzTargetListDevices | str, open_enum_validator(XAmzTargetListDevices)
]
