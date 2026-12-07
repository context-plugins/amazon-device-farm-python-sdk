from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTest(str, Enum):
    DEVICE_FARM_20150623_GET_TEST = "DeviceFarm_20150623.GetTest"

    __str__ = str.__str__


XAmzTargetGetTestOrStr: TypeAlias = Annotated[XAmzTargetGetTest | str, open_enum_validator(XAmzTargetGetTest)]
