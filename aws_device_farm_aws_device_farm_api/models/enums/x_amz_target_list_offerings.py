from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListOfferings(str, Enum):
    DEVICE_FARM_20150623_LIST_OFFERINGS = "DeviceFarm_20150623.ListOfferings"

    __str__ = str.__str__


XAmzTargetListOfferingsOrStr: TypeAlias = Annotated[
    XAmzTargetListOfferings | str, open_enum_validator(XAmzTargetListOfferings)
]
