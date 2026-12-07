from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRunInsights(str, Enum):
    """The status of the insights report for the run."""

    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    SKIPPED = "SKIPPED"
    ERRORED = "ERRORED"

    __str__ = str.__str__


StatusRunInsightsOrStr: TypeAlias = Annotated[StatusRunInsights | str, open_enum_validator(StatusRunInsights)]
