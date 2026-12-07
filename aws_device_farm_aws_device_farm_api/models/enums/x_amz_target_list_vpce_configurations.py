from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListVpceConfigurations(str, Enum):
    DEVICE_FARM_20150623_LIST_VPCE_CONFIGURATIONS = "DeviceFarm_20150623.ListVPCEConfigurations"

    __str__ = str.__str__


XAmzTargetListVpceConfigurationsOrStr: TypeAlias = Annotated[
    XAmzTargetListVpceConfigurations | str, open_enum_validator(XAmzTargetListVpceConfigurations)
]
