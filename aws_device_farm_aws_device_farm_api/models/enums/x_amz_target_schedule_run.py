from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetScheduleRun(str, Enum):
    DEVICE_FARM_20150623_SCHEDULE_RUN = "DeviceFarm_20150623.ScheduleRun"

    __str__ = str.__str__


XAmzTargetScheduleRunOrStr: TypeAlias = Annotated[
    XAmzTargetScheduleRun | str, open_enum_validator(XAmzTargetScheduleRun)
]
