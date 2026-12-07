from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_grid_session_action import TestGridSessionAction, TestGridSessionActionDict


class ListTestGridSessionActionsResult(SdkBaseModel):
    actions: Optional[list[TestGridSessionAction]] = UNSET
    """The action taken by the session."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token."""


class ListTestGridSessionActionsResultDict(TypedDict):
    actions: NotRequired[list[TestGridSessionActionDict]]
    next_token: NotRequired[str]
