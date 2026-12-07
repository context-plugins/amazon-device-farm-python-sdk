from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InteractionMode(str, Enum):
    """The interaction mode of the remote access session. Changing the interactive mode of remote access sessions is no
    longer available."""

    INTERACTIVE = "INTERACTIVE"
    NO_VIDEO = "NO_VIDEO"
    VIDEO_ONLY = "VIDEO_ONLY"

    __str__ = str.__str__


InteractionModeOrStr: TypeAlias = Annotated[InteractionMode | str, open_enum_validator(InteractionMode)]
