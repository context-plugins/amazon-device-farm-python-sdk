from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_grid_session import TestGridSession, TestGridSessionDict


class ListTestGridSessionsResult(SdkBaseModel):
    test_grid_sessions: Optional[list[TestGridSession]] = Field(default=UNSET, alias="testGridSessions")
    """The sessions that match the criteria in a ListTestGridSessionsRequest."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token."""


class ListTestGridSessionsResultDict(TypedDict):
    test_grid_sessions: NotRequired[list[TestGridSessionDict]]
    next_token: NotRequired[str]
