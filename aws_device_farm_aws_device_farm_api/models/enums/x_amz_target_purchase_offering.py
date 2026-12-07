from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPurchaseOffering(str, Enum):
    DEVICE_FARM_20150623_PURCHASE_OFFERING = "DeviceFarm_20150623.PurchaseOffering"

    __str__ = str.__str__


XAmzTargetPurchaseOfferingOrStr: TypeAlias = Annotated[
    XAmzTargetPurchaseOffering | str, open_enum_validator(XAmzTargetPurchaseOffering)
]
