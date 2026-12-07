from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListUniqueProblems(str, Enum):
    DEVICE_FARM_20150623_LIST_UNIQUE_PROBLEMS = "DeviceFarm_20150623.ListUniqueProblems"

    __str__ = str.__str__


XAmzTargetListUniqueProblemsOrStr: TypeAlias = Annotated[
    XAmzTargetListUniqueProblems | str, open_enum_validator(XAmzTargetListUniqueProblems)
]
