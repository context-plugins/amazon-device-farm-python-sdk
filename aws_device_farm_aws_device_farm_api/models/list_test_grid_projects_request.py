from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTestGridProjectsRequest(SdkBaseModel):
    max_result: Optional[int] = Field(default=UNSET, alias="maxResult")
    """Return no more than this number of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """From a response, used to continue a paginated listing."""


class ListTestGridProjectsRequestDict(TypedDict):
    max_result: NotRequired[int]
    next_token: NotRequired[str]
