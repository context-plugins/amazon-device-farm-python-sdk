from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSuite(str, Enum):
    DEVICE_FARM_20150623_GET_SUITE = "DeviceFarm_20150623.GetSuite"

    __str__ = str.__str__


XAmzTargetGetSuiteOrStr: TypeAlias = Annotated[XAmzTargetGetSuite | str, open_enum_validator(XAmzTargetGetSuite)]
