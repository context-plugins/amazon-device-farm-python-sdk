from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTestGridProject(str, Enum):
    DEVICE_FARM_20150623_UPDATE_TEST_GRID_PROJECT = "DeviceFarm_20150623.UpdateTestGridProject"

    __str__ = str.__str__


XAmzTargetUpdateTestGridProjectOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTestGridProject | str, open_enum_validator(XAmzTargetUpdateTestGridProject)
]
