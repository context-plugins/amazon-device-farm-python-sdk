from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListNetworkProfiles(str, Enum):
    DEVICE_FARM_20150623_LIST_NETWORK_PROFILES = "DeviceFarm_20150623.ListNetworkProfiles"

    __str__ = str.__str__


XAmzTargetListNetworkProfilesOrStr: TypeAlias = Annotated[
    XAmzTargetListNetworkProfiles | str, open_enum_validator(XAmzTargetListNetworkProfiles)
]
