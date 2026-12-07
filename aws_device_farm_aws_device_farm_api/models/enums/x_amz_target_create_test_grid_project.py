from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateTestGridProject(str, Enum):
    DEVICE_FARM_20150623_CREATE_TEST_GRID_PROJECT = "DeviceFarm_20150623.CreateTestGridProject"

    __str__ = str.__str__


XAmzTargetCreateTestGridProjectOrStr: TypeAlias = Annotated[
    XAmzTargetCreateTestGridProject | str, open_enum_validator(XAmzTargetCreateTestGridProject)
]
