from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInstanceProfile(str, Enum):
    DEVICE_FARM_20150623_GET_INSTANCE_PROFILE = "DeviceFarm_20150623.GetInstanceProfile"

    __str__ = str.__str__


XAmzTargetGetInstanceProfileOrStr: TypeAlias = Annotated[
    XAmzTargetGetInstanceProfile | str, open_enum_validator(XAmzTargetGetInstanceProfile)
]
