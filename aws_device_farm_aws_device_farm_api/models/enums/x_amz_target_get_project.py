from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetProject(str, Enum):
    DEVICE_FARM_20150623_GET_PROJECT = "DeviceFarm_20150623.GetProject"

    __str__ = str.__str__


XAmzTargetGetProjectOrStr: TypeAlias = Annotated[XAmzTargetGetProject | str, open_enum_validator(XAmzTargetGetProject)]
