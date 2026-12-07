from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateInstanceProfile(str, Enum):
    DEVICE_FARM_20150623_CREATE_INSTANCE_PROFILE = "DeviceFarm_20150623.CreateInstanceProfile"

    __str__ = str.__str__


XAmzTargetCreateInstanceProfileOrStr: TypeAlias = Annotated[
    XAmzTargetCreateInstanceProfile | str, open_enum_validator(XAmzTargetCreateInstanceProfile)
]
