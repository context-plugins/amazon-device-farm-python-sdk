from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopRemoteAccessSession(str, Enum):
    DEVICE_FARM_20150623_STOP_REMOTE_ACCESS_SESSION = "DeviceFarm_20150623.StopRemoteAccessSession"

    __str__ = str.__str__


XAmzTargetStopRemoteAccessSessionOrStr: TypeAlias = Annotated[
    XAmzTargetStopRemoteAccessSession | str, open_enum_validator(XAmzTargetStopRemoteAccessSession)
]
