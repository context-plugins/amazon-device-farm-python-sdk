from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_grid_session_artifact import TestGridSessionArtifact, TestGridSessionArtifactDict


class ListTestGridSessionArtifactsResult(SdkBaseModel):
    artifacts: Optional[list[TestGridSessionArtifact]] = UNSET
    """A list of test grid session artifacts for a TestGridSession."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token."""


class ListTestGridSessionArtifactsResultDict(TypedDict):
    artifacts: NotRequired[list[TestGridSessionArtifactDict]]
    next_token: NotRequired[str]
