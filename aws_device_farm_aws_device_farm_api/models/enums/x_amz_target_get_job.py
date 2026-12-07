from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetJob(str, Enum):
    DEVICE_FARM_20150623_GET_JOB = "DeviceFarm_20150623.GetJob"

    __str__ = str.__str__


XAmzTargetGetJobOrStr: TypeAlias = Annotated[XAmzTargetGetJob | str, open_enum_validator(XAmzTargetGetJob)]
