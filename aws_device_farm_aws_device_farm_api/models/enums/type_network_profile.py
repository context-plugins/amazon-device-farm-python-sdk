from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeNetworkProfile(str, Enum):
    """The type of network profile. Valid values are listed here."""

    CURATED = "CURATED"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


TypeNetworkProfileOrStr: TypeAlias = Annotated[TypeNetworkProfile | str, open_enum_validator(TypeNetworkProfile)]
