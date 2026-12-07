from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSuites(str, Enum):
    DEVICE_FARM_20150623_LIST_SUITES = "DeviceFarm_20150623.ListSuites"

    __str__ = str.__str__


XAmzTargetListSuitesOrStr: TypeAlias = Annotated[XAmzTargetListSuites | str, open_enum_validator(XAmzTargetListSuites)]
