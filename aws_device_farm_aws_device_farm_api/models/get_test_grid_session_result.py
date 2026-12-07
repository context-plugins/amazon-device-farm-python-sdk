from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_grid_session import TestGridSession, TestGridSessionDict


class GetTestGridSessionResult(SdkBaseModel):
    test_grid_session: Optional[TestGridSession] = Field(default=UNSET, alias="testGridSession")


class GetTestGridSessionResultDict(TypedDict):
    test_grid_session: NotRequired[TestGridSessionDict]
