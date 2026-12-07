from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRemoteAccessSession(str, Enum):
    DEVICE_FARM_20150623_GET_REMOTE_ACCESS_SESSION = "DeviceFarm_20150623.GetRemoteAccessSession"

    __str__ = str.__str__


XAmzTargetGetRemoteAccessSessionOrStr: TypeAlias = Annotated[
    XAmzTargetGetRemoteAccessSession | str, open_enum_validator(XAmzTargetGetRemoteAccessSession)
]
