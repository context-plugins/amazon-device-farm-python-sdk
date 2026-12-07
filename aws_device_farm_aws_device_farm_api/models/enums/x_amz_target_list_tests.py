from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTests(str, Enum):
    DEVICE_FARM_20150623_LIST_TESTS = "DeviceFarm_20150623.ListTests"

    __str__ = str.__str__


XAmzTargetListTestsOrStr: TypeAlias = Annotated[XAmzTargetListTests | str, open_enum_validator(XAmzTargetListTests)]
