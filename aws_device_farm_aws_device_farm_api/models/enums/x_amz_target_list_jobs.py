from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListJobs(str, Enum):
    DEVICE_FARM_20150623_LIST_JOBS = "DeviceFarm_20150623.ListJobs"

    __str__ = str.__str__


XAmzTargetListJobsOrStr: TypeAlias = Annotated[XAmzTargetListJobs | str, open_enum_validator(XAmzTargetListJobs)]
