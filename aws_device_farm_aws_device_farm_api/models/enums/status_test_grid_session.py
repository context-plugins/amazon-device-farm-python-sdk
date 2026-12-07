from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTestGridSession(str, Enum):
    """The state of the session."""

    ACTIVE = "ACTIVE"
    CLOSED = "CLOSED"
    ERRORED = "ERRORED"

    __str__ = str.__str__


StatusTestGridSessionOrStr: TypeAlias = Annotated[
    StatusTestGridSession | str, open_enum_validator(StatusTestGridSession)
]
