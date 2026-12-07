from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteUpload(str, Enum):
    DEVICE_FARM_20150623_DELETE_UPLOAD = "DeviceFarm_20150623.DeleteUpload"

    __str__ = str.__str__


XAmzTargetDeleteUploadOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteUpload | str, open_enum_validator(XAmzTargetDeleteUpload)
]
