from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListInstanceProfiles(str, Enum):
    DEVICE_FARM_20150623_LIST_INSTANCE_PROFILES = "DeviceFarm_20150623.ListInstanceProfiles"

    __str__ = str.__str__


XAmzTargetListInstanceProfilesOrStr: TypeAlias = Annotated[
    XAmzTargetListInstanceProfiles | str, open_enum_validator(XAmzTargetListInstanceProfiles)
]
