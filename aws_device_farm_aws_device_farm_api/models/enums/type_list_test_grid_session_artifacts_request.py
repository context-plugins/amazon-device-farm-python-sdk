from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListTestGridSessionArtifactsRequest(str, Enum):
    """Limit results to a specified type of artifact."""

    VIDEO = "VIDEO"
    LOG = "LOG"

    __str__ = str.__str__


TypeListTestGridSessionArtifactsRequestOrStr: TypeAlias = Annotated[
    TypeListTestGridSessionArtifactsRequest | str, open_enum_validator(TypeListTestGridSessionArtifactsRequest)
]
