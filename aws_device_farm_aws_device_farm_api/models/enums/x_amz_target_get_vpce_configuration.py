from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetVpceConfiguration(str, Enum):
    DEVICE_FARM_20150623_GET_VPCE_CONFIGURATION = "DeviceFarm_20150623.GetVPCEConfiguration"

    __str__ = str.__str__


XAmzTargetGetVpceConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetVpceConfiguration | str, open_enum_validator(XAmzTargetGetVpceConfiguration)
]
