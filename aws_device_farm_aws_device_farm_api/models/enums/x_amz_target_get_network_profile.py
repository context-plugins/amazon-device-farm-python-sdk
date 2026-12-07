from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetNetworkProfile(str, Enum):
    DEVICE_FARM_20150623_GET_NETWORK_PROFILE = "DeviceFarm_20150623.GetNetworkProfile"

    __str__ = str.__str__


XAmzTargetGetNetworkProfileOrStr: TypeAlias = Annotated[
    XAmzTargetGetNetworkProfile | str, open_enum_validator(XAmzTargetGetNetworkProfile)
]
