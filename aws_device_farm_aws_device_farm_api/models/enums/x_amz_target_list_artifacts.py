from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListArtifacts(str, Enum):
    DEVICE_FARM_20150623_LIST_ARTIFACTS = "DeviceFarm_20150623.ListArtifacts"

    __str__ = str.__str__


XAmzTargetListArtifactsOrStr: TypeAlias = Annotated[
    XAmzTargetListArtifacts | str, open_enum_validator(XAmzTargetListArtifacts)
]
