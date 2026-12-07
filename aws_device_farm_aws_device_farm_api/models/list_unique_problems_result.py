from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListUniqueProblemsResult(SdkBaseModel):
    unique_problems: Optional[dict[str, Any]] = Field(default=UNSET, alias="uniqueProblems")
    """Information about the unique problems. Allowed values include: PENDING PASSED WARNED FAILED SKIPPED ERRORED
    STOPPED"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the number of items that are returned is significantly large, this is an identifier that is also returned. It
    can be used in a subsequent call to this operation to return the next set of items in the list."""


class ListUniqueProblemsResultDict(TypedDict):
    unique_problems: NotRequired[dict[str, Any]]
    next_token: NotRequired[str]
