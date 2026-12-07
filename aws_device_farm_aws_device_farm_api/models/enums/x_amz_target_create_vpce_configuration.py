from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateVpceConfiguration(str, Enum):
    DEVICE_FARM_20150623_CREATE_VPCE_CONFIGURATION = "DeviceFarm_20150623.CreateVPCEConfiguration"

    __str__ = str.__str__


XAmzTargetCreateVpceConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetCreateVpceConfiguration | str, open_enum_validator(XAmzTargetCreateVpceConfiguration)
]
