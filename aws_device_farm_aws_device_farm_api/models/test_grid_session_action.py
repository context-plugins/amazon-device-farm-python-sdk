from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TestGridSessionAction(SdkBaseModel):
    action: Optional[str] = UNSET
    """The action taken by the session."""

    started: Optional[RFC3339DateTime] = UNSET
    """The time that the session invoked the action."""

    duration: Optional[int] = UNSET
    """The time, in milliseconds, that the action took to complete in the browser."""

    status_code: Optional[str] = Field(default=UNSET, alias="statusCode")
    """HTTP status code returned to the browser when the action was taken."""

    request_method: Optional[str] = Field(default=UNSET, alias="requestMethod")
    """HTTP method that the browser used to make the request."""


class TestGridSessionActionDict(TypedDict):
    action: NotRequired[str]
    started: NotRequired[RFC3339DateTime]
    duration: NotRequired[int]
    status_code: NotRequired[str]
    request_method: NotRequired[str]
