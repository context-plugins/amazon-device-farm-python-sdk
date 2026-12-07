from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateRemoteAccessSession(str, Enum):
    DEVICE_FARM_20150623_CREATE_REMOTE_ACCESS_SESSION = "DeviceFarm_20150623.CreateRemoteAccessSession"

    __str__ = str.__str__


XAmzTargetCreateRemoteAccessSessionOrStr: TypeAlias = Annotated[
    XAmzTargetCreateRemoteAccessSession | str, open_enum_validator(XAmzTargetCreateRemoteAccessSession)
]
