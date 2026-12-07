from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateInstanceProfile(str, Enum):
    DEVICE_FARM_20150623_UPDATE_INSTANCE_PROFILE = "DeviceFarm_20150623.UpdateInstanceProfile"

    __str__ = str.__str__


XAmzTargetUpdateInstanceProfileOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateInstanceProfile | str, open_enum_validator(XAmzTargetUpdateInstanceProfile)
]
