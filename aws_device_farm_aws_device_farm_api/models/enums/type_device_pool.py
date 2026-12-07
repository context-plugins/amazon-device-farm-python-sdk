from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDevicePool(str, Enum):
    """The device pool's type. Allowed values include: CURATED: A device pool that is created and managed by AWS Device
    Farm. PRIVATE: A device pool that is created and managed by the device pool developer."""

    CURATED = "CURATED"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


TypeDevicePoolOrStr: TypeAlias = Annotated[TypeDevicePool | str, open_enum_validator(TypeDevicePool)]
