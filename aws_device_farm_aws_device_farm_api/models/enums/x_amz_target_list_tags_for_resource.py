from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTagsForResource(str, Enum):
    DEVICE_FARM_20150623_LIST_TAGS_FOR_RESOURCE = "DeviceFarm_20150623.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetListTagsForResourceOrStr: TypeAlias = Annotated[
    XAmzTargetListTagsForResource | str, open_enum_validator(XAmzTargetListTagsForResource)
]
