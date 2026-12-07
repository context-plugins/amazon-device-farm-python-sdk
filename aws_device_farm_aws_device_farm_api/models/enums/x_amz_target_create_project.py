from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateProject(str, Enum):
    DEVICE_FARM_20150623_CREATE_PROJECT = "DeviceFarm_20150623.CreateProject"

    __str__ = str.__str__


XAmzTargetCreateProjectOrStr: TypeAlias = Annotated[
    XAmzTargetCreateProject | str, open_enum_validator(XAmzTargetCreateProject)
]
