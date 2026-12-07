from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_list_test_grid_session_artifacts_request import TypeListTestGridSessionArtifactsRequestOrStr


class ListTestGridSessionArtifactsRequest(SdkBaseModel):
    session_arn: str = Field(alias="sessionArn")
    """The ARN of a TestGridSession."""

    type_: Optional[TypeListTestGridSessionArtifactsRequestOrStr] = Field(default=UNSET, alias="type")
    """Limit results to a specified type of artifact."""

    max_result: Optional[int] = Field(default=UNSET, alias="maxResult")
    """The maximum number of results to be returned by a request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token."""


class ListTestGridSessionArtifactsRequestDict(TypedDict):
    session_arn: str
    type_: NotRequired[TypeListTestGridSessionArtifactsRequestOrStr]
    max_result: NotRequired[int]
    next_token: NotRequired[str]
