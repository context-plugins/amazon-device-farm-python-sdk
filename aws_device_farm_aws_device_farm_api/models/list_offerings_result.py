from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .offering import Offering, OfferingDict


class ListOfferingsResult(SdkBaseModel):
    offerings: Optional[list[Offering]] = UNSET
    """A value that represents the list offering results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class ListOfferingsResultDict(TypedDict):
    offerings: NotRequired[list[OfferingDict]]
    next_token: NotRequired[str]
