from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopRun(str, Enum):
    DEVICE_FARM_20150623_STOP_RUN = "DeviceFarm_20150623.StopRun"

    __str__ = str.__str__


XAmzTargetStopRunOrStr: TypeAlias = Annotated[XAmzTargetStopRun | str, open_enum_validator(XAmzTargetStopRun)]
