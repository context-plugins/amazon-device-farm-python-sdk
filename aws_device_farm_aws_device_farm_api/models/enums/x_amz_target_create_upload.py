from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateUpload(str, Enum):
    DEVICE_FARM_20150623_CREATE_UPLOAD = "DeviceFarm_20150623.CreateUpload"

    __str__ = str.__str__


XAmzTargetCreateUploadOrStr: TypeAlias = Annotated[
    XAmzTargetCreateUpload | str, open_enum_validator(XAmzTargetCreateUpload)
]
