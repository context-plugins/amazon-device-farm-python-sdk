from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRuns(str, Enum):
    DEVICE_FARM_20150623_LIST_RUNS = "DeviceFarm_20150623.ListRuns"

    __str__ = str.__str__


XAmzTargetListRunsOrStr: TypeAlias = Annotated[XAmzTargetListRuns | str, open_enum_validator(XAmzTargetListRuns)]
