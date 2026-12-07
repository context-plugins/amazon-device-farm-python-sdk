from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetInstallToRemoteAccessSession(str, Enum):
    DEVICE_FARM_20150623_INSTALL_TO_REMOTE_ACCESS_SESSION = "DeviceFarm_20150623.InstallToRemoteAccessSession"

    __str__ = str.__str__


XAmzTargetInstallToRemoteAccessSessionOrStr: TypeAlias = Annotated[
    XAmzTargetInstallToRemoteAccessSession | str, open_enum_validator(XAmzTargetInstallToRemoteAccessSession)
]
