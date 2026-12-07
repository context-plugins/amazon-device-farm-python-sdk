from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetUpload(str, Enum):
    DEVICE_FARM_20150623_GET_UPLOAD = "DeviceFarm_20150623.GetUpload"

    __str__ = str.__str__


XAmzTargetGetUploadOrStr: TypeAlias = Annotated[XAmzTargetGetUpload | str, open_enum_validator(XAmzTargetGetUpload)]
