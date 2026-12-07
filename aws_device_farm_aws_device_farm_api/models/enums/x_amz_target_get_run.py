from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRun(str, Enum):
    DEVICE_FARM_20150623_GET_RUN = "DeviceFarm_20150623.GetRun"

    __str__ = str.__str__


XAmzTargetGetRunOrStr: TypeAlias = Annotated[XAmzTargetGetRun | str, open_enum_validator(XAmzTargetGetRun)]
