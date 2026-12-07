from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetOfferingStatus(str, Enum):
    DEVICE_FARM_20150623_GET_OFFERING_STATUS = "DeviceFarm_20150623.GetOfferingStatus"

    __str__ = str.__str__


XAmzTargetGetOfferingStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetOfferingStatus | str, open_enum_validator(XAmzTargetGetOfferingStatus)
]
