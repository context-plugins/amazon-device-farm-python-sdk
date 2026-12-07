from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteProject(str, Enum):
    DEVICE_FARM_20150623_DELETE_PROJECT = "DeviceFarm_20150623.DeleteProject"

    __str__ = str.__str__


XAmzTargetDeleteProjectOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteProject | str, open_enum_validator(XAmzTargetDeleteProject)
]
