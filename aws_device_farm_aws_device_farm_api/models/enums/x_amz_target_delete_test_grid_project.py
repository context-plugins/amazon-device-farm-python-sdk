from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteTestGridProject(str, Enum):
    DEVICE_FARM_20150623_DELETE_TEST_GRID_PROJECT = "DeviceFarm_20150623.DeleteTestGridProject"

    __str__ = str.__str__


XAmzTargetDeleteTestGridProjectOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteTestGridProject | str, open_enum_validator(XAmzTargetDeleteTestGridProject)
]
