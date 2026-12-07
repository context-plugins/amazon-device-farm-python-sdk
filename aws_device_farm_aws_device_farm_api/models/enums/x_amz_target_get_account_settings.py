from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAccountSettings(str, Enum):
    DEVICE_FARM_20150623_GET_ACCOUNT_SETTINGS = "DeviceFarm_20150623.GetAccountSettings"

    __str__ = str.__str__


XAmzTargetGetAccountSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetGetAccountSettings | str, open_enum_validator(XAmzTargetGetAccountSettings)
]
