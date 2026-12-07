from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTestGridSessions(str, Enum):
    DEVICE_FARM_20150623_LIST_TEST_GRID_SESSIONS = "DeviceFarm_20150623.ListTestGridSessions"

    __str__ = str.__str__


XAmzTargetListTestGridSessionsOrStr: TypeAlias = Annotated[
    XAmzTargetListTestGridSessions | str, open_enum_validator(XAmzTargetListTestGridSessions)
]
