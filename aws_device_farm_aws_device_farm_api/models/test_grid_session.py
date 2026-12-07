from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_test_grid_session import StatusTestGridSessionOrStr


class TestGridSession(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the session."""

    status: Optional[StatusTestGridSessionOrStr] = UNSET
    """The state of the session."""

    created: Optional[RFC3339DateTime] = UNSET
    """The time that the session was started."""

    ended: Optional[RFC3339DateTime] = UNSET
    """The time the session ended."""

    billing_minutes: Optional[float] = Field(default=UNSET, alias="billingMinutes")
    """The number of billed minutes that were used for this session."""

    selenium_properties: Optional[str] = Field(default=UNSET, alias="seleniumProperties")
    """A JSON object of options and parameters passed to the Selenium WebDriver."""


class TestGridSessionDict(TypedDict):
    arn: NotRequired[str]
    status: NotRequired[StatusTestGridSessionOrStr]
    created: NotRequired[RFC3339DateTime]
    ended: NotRequired[RFC3339DateTime]
    billing_minutes: NotRequired[float]
    selenium_properties: NotRequired[str]
