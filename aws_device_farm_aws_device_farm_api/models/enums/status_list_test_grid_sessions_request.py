from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListTestGridSessionsRequest(str, Enum):
    """Return only sessions in this state."""

    ACTIVE = "ACTIVE"
    CLOSED = "CLOSED"
    ERRORED = "ERRORED"

    __str__ = str.__str__


StatusListTestGridSessionsRequestOrStr: TypeAlias = Annotated[
    StatusListTestGridSessionsRequest | str, open_enum_validator(StatusListTestGridSessionsRequest)
]
