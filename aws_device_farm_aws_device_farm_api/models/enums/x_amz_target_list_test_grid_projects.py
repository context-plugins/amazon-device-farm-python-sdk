from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTestGridProjects(str, Enum):
    DEVICE_FARM_20150623_LIST_TEST_GRID_PROJECTS = "DeviceFarm_20150623.ListTestGridProjects"

    __str__ = str.__str__


XAmzTargetListTestGridProjectsOrStr: TypeAlias = Annotated[
    XAmzTargetListTestGridProjects | str, open_enum_validator(XAmzTargetListTestGridProjects)
]
