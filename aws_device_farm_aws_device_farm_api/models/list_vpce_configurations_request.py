from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListVpceConfigurationsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """An integer that specifies the maximum number of items you want to return in the API response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class ListVpceConfigurationsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
