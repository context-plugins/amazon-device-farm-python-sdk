from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeOffering(str, Enum):
    """The type of offering (for example, RECURRING) for a device."""

    RECURRING = "RECURRING"

    __str__ = str.__str__


TypeOfferingOrStr: TypeAlias = Annotated[TypeOffering | str, open_enum_validator(TypeOffering)]
