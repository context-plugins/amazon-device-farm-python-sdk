from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRemoteAccessSession(str, Enum):
    DEVICE_FARM_20150623_DELETE_REMOTE_ACCESS_SESSION = "DeviceFarm_20150623.DeleteRemoteAccessSession"

    __str__ = str.__str__


XAmzTargetDeleteRemoteAccessSessionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRemoteAccessSession | str, open_enum_validator(XAmzTargetDeleteRemoteAccessSession)
]
