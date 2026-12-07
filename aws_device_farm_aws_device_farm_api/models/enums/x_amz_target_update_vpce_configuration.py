from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateVpceConfiguration(str, Enum):
    DEVICE_FARM_20150623_UPDATE_VPCE_CONFIGURATION = "DeviceFarm_20150623.UpdateVPCEConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateVpceConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateVpceConfiguration | str, open_enum_validator(XAmzTargetUpdateVpceConfiguration)
]
