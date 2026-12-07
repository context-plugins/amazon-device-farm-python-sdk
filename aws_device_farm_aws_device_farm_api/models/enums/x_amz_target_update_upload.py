from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateUpload(str, Enum):
    DEVICE_FARM_20150623_UPDATE_UPLOAD = "DeviceFarm_20150623.UpdateUpload"

    __str__ = str.__str__


XAmzTargetUpdateUploadOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateUpload | str, open_enum_validator(XAmzTargetUpdateUpload)
]
