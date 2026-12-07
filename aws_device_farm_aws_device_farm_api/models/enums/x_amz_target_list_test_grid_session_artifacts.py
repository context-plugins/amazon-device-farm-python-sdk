from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTestGridSessionArtifacts(str, Enum):
    DEVICE_FARM_20150623_LIST_TEST_GRID_SESSION_ARTIFACTS = "DeviceFarm_20150623.ListTestGridSessionArtifacts"

    __str__ = str.__str__


XAmzTargetListTestGridSessionArtifactsOrStr: TypeAlias = Annotated[
    XAmzTargetListTestGridSessionArtifacts | str, open_enum_validator(XAmzTargetListTestGridSessionArtifacts)
]
