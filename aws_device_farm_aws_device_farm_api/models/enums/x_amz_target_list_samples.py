from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSamples(str, Enum):
    DEVICE_FARM_20150623_LIST_SAMPLES = "DeviceFarm_20150623.ListSamples"

    __str__ = str.__str__


XAmzTargetListSamplesOrStr: TypeAlias = Annotated[
    XAmzTargetListSamples | str, open_enum_validator(XAmzTargetListSamples)
]
