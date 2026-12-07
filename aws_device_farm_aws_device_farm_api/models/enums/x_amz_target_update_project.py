from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateProject(str, Enum):
    DEVICE_FARM_20150623_UPDATE_PROJECT = "DeviceFarm_20150623.UpdateProject"

    __str__ = str.__str__


XAmzTargetUpdateProjectOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateProject | str, open_enum_validator(XAmzTargetUpdateProject)
]
