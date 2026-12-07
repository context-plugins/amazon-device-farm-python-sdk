from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTestsRequest(SdkBaseModel):
    arn: str
    """The test suite's Amazon Resource Name (ARN)."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class ListTestsRequestDict(TypedDict):
    arn: str
    next_token: NotRequired[str]
