from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDevice(str, Enum):
    DEVICE_FARM_20150623_GET_DEVICE = "DeviceFarm_20150623.GetDevice"

    __str__ = str.__str__


XAmzTargetGetDeviceOrStr: TypeAlias = Annotated[XAmzTargetGetDevice | str, open_enum_validator(XAmzTargetGetDevice)]
