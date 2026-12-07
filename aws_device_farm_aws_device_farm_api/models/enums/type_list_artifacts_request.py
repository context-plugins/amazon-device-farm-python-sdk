from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListArtifactsRequest(str, Enum):
    """The artifacts' type. Allowed values include: FILE LOG SCREENSHOT"""

    SCREENSHOT = "SCREENSHOT"
    FILE = "FILE"
    LOG = "LOG"

    __str__ = str.__str__


TypeListArtifactsRequestOrStr: TypeAlias = Annotated[
    TypeListArtifactsRequest | str, open_enum_validator(TypeListArtifactsRequest)
]
