from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteNetworkProfile(str, Enum):
    DEVICE_FARM_20150623_DELETE_NETWORK_PROFILE = "DeviceFarm_20150623.DeleteNetworkProfile"

    __str__ = str.__str__


XAmzTargetDeleteNetworkProfileOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteNetworkProfile | str, open_enum_validator(XAmzTargetDeleteNetworkProfile)
]
