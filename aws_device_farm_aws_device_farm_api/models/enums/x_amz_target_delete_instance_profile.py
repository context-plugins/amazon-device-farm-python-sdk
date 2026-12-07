from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteInstanceProfile(str, Enum):
    DEVICE_FARM_20150623_DELETE_INSTANCE_PROFILE = "DeviceFarm_20150623.DeleteInstanceProfile"

    __str__ = str.__str__


XAmzTargetDeleteInstanceProfileOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteInstanceProfile | str, open_enum_validator(XAmzTargetDeleteInstanceProfile)
]
