from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTestGridSessionActions(str, Enum):
    DEVICE_FARM_20150623_LIST_TEST_GRID_SESSION_ACTIONS = "DeviceFarm_20150623.ListTestGridSessionActions"

    __str__ = str.__str__


XAmzTargetListTestGridSessionActionsOrStr: TypeAlias = Annotated[
    XAmzTargetListTestGridSessionActions | str, open_enum_validator(XAmzTargetListTestGridSessionActions)
]
