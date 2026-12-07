from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListUploads(str, Enum):
    DEVICE_FARM_20150623_LIST_UPLOADS = "DeviceFarm_20150623.ListUploads"

    __str__ = str.__str__


XAmzTargetListUploadsOrStr: TypeAlias = Annotated[
    XAmzTargetListUploads | str, open_enum_validator(XAmzTargetListUploads)
]
