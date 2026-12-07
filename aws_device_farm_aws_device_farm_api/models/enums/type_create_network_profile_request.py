from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeCreateNetworkProfileRequest(str, Enum):
    """The type of network profile to create. Valid values are listed here."""

    CURATED = "CURATED"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


TypeCreateNetworkProfileRequestOrStr: TypeAlias = Annotated[
    TypeCreateNetworkProfileRequest | str, open_enum_validator(TypeCreateNetworkProfileRequest)
]
