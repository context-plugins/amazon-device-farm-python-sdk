from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListProjects(str, Enum):
    DEVICE_FARM_20150623_LIST_PROJECTS = "DeviceFarm_20150623.ListProjects"

    __str__ = str.__str__


XAmzTargetListProjectsOrStr: TypeAlias = Annotated[
    XAmzTargetListProjects | str, open_enum_validator(XAmzTargetListProjects)
]
