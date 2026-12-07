from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDeviceInstances(str, Enum):
    DEVICE_FARM_20150623_LIST_DEVICE_INSTANCES = "DeviceFarm_20150623.ListDeviceInstances"

    __str__ = str.__str__


XAmzTargetListDeviceInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetListDeviceInstances | str, open_enum_validator(XAmzTargetListDeviceInstances)
]
