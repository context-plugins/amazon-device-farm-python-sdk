from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTestGridSessionActionsRequest(SdkBaseModel):
    session_arn: str = Field(alias="sessionArn")
    """The ARN of the session to retrieve."""

    max_result: Optional[int] = Field(default=UNSET, alias="maxResult")
    """The maximum number of sessions to return per response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token."""


class ListTestGridSessionActionsRequestDict(TypedDict):
    session_arn: str
    max_result: NotRequired[int]
    next_token: NotRequired[str]
