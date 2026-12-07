from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRenewOffering(str, Enum):
    DEVICE_FARM_20150623_RENEW_OFFERING = "DeviceFarm_20150623.RenewOffering"

    __str__ = str.__str__


XAmzTargetRenewOfferingOrStr: TypeAlias = Annotated[
    XAmzTargetRenewOffering | str, open_enum_validator(XAmzTargetRenewOffering)
]
