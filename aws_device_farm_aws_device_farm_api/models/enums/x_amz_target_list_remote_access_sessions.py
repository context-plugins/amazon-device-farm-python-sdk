from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRemoteAccessSessions(str, Enum):
    DEVICE_FARM_20150623_LIST_REMOTE_ACCESS_SESSIONS = "DeviceFarm_20150623.ListRemoteAccessSessions"

    __str__ = str.__str__


XAmzTargetListRemoteAccessSessionsOrStr: TypeAlias = Annotated[
    XAmzTargetListRemoteAccessSessions | str, open_enum_validator(XAmzTargetListRemoteAccessSessions)
]
