from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeTestGridSessionArtifact(str, Enum):
    """The kind of artifact."""

    UNKNOWN = "UNKNOWN"
    VIDEO = "VIDEO"
    SELENIUM_LOG = "SELENIUM_LOG"

    __str__ = str.__str__


TypeTestGridSessionArtifactOrStr: TypeAlias = Annotated[
    TypeTestGridSessionArtifact | str, open_enum_validator(TypeTestGridSessionArtifact)
]
