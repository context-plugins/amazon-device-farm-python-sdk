from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test import Test, TestDict


class ListTestsResult(SdkBaseModel):
    tests: Optional[list[Test]] = UNSET
    """Information about the tests."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the number of items that are returned is significantly large, this is an identifier that is also returned. It
    can be used in a subsequent call to this operation to return the next set of items in the list."""


class ListTestsResultDict(TypedDict):
    tests: NotRequired[list[TestDict]]
    next_token: NotRequired[str]
