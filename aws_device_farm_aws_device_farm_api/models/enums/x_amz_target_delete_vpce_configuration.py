from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteVpceConfiguration(str, Enum):
    DEVICE_FARM_20150623_DELETE_VPCE_CONFIGURATION = "DeviceFarm_20150623.DeleteVPCEConfiguration"

    __str__ = str.__str__


XAmzTargetDeleteVpceConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteVpceConfiguration | str, open_enum_validator(XAmzTargetDeleteVpceConfiguration)
]
