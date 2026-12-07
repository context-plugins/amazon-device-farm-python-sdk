from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTestGridProject(str, Enum):
    DEVICE_FARM_20150623_GET_TEST_GRID_PROJECT = "DeviceFarm_20150623.GetTestGridProject"

    __str__ = str.__str__


XAmzTargetGetTestGridProjectOrStr: TypeAlias = Annotated[
    XAmzTargetGetTestGridProject | str, open_enum_validator(XAmzTargetGetTestGridProject)
]
