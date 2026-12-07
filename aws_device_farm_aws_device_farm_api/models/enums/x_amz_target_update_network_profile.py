from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateNetworkProfile(str, Enum):
    DEVICE_FARM_20150623_UPDATE_NETWORK_PROFILE = "DeviceFarm_20150623.UpdateNetworkProfile"

    __str__ = str.__str__


XAmzTargetUpdateNetworkProfileOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateNetworkProfile | str, open_enum_validator(XAmzTargetUpdateNetworkProfile)
]
