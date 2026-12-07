from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListOfferingPromotions(str, Enum):
    DEVICE_FARM_20150623_LIST_OFFERING_PROMOTIONS = "DeviceFarm_20150623.ListOfferingPromotions"

    __str__ = str.__str__


XAmzTargetListOfferingPromotionsOrStr: TypeAlias = Annotated[
    XAmzTargetListOfferingPromotions | str, open_enum_validator(XAmzTargetListOfferingPromotions)
]
