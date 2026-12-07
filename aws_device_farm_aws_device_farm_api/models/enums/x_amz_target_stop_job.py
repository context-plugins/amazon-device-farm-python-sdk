from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopJob(str, Enum):
    DEVICE_FARM_20150623_STOP_JOB = "DeviceFarm_20150623.StopJob"

    __str__ = str.__str__


XAmzTargetStopJobOrStr: TypeAlias = Annotated[XAmzTargetStopJob | str, open_enum_validator(XAmzTargetStopJob)]
