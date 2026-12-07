from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeCurated(str, Enum):
    """The type of network profile to return information about. Valid values are listed here."""

    CURATED = "CURATED"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


TypeCuratedOrStr: TypeAlias = Annotated[TypeCurated | str, open_enum_validator(TypeCurated)]
