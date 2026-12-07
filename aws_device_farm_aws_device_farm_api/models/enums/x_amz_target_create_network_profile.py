from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateNetworkProfile(str, Enum):
    DEVICE_FARM_20150623_CREATE_NETWORK_PROFILE = "DeviceFarm_20150623.CreateNetworkProfile"

    __str__ = str.__str__


XAmzTargetCreateNetworkProfileOrStr: TypeAlias = Annotated[
    XAmzTargetCreateNetworkProfile | str, open_enum_validator(XAmzTargetCreateNetworkProfile)
]
