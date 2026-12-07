from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusJobInsights(str, Enum):
    """The status of the insights report for the job."""

    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    SKIPPED = "SKIPPED"
    ERRORED = "ERRORED"

    __str__ = str.__str__


StatusJobInsightsOrStr: TypeAlias = Annotated[StatusJobInsights | str, open_enum_validator(StatusJobInsights)]
