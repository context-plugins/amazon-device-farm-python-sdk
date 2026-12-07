from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .suite import Suite, SuiteDict


class ListSuitesResult(SdkBaseModel):
    suites: Optional[list[Suite]] = UNSET
    """Information about the suites."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the number of items that are returned is significantly large, this is an identifier that is also returned. It
    can be used in a subsequent call to this operation to return the next set of items in the list."""


class ListSuitesResultDict(TypedDict):
    suites: NotRequired[list[SuiteDict]]
    next_token: NotRequired[str]
