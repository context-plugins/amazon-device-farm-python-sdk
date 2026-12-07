from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListRemoteAccessSessionsRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the project about which you are requesting information."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class ListRemoteAccessSessionsRequestDict(TypedDict):
    arn: str
    next_token: NotRequired[str]
