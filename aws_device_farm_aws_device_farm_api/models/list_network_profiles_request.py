from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_curated import TypeCuratedOrStr


class ListNetworkProfilesRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the project for which you want to list network profiles."""

    type_: Optional[TypeCuratedOrStr] = Field(default=UNSET, alias="type")
    """The type of network profile to return information about. Valid values are listed here."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class ListNetworkProfilesRequestDict(TypedDict):
    arn: str
    type_: NotRequired[TypeCuratedOrStr]
    next_token: NotRequired[str]
