from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .offering_status import OfferingStatus, OfferingStatusDict


class GetOfferingStatusResult(SdkBaseModel):
    current: Optional[dict[str, OfferingStatus]] = UNSET
    """When specified, gets the offering status for the current period."""

    next_period: Optional[dict[str, OfferingStatus]] = Field(default=UNSET, alias="nextPeriod")
    """When specified, gets the offering status for the next period."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class GetOfferingStatusResultDict(TypedDict):
    current: NotRequired[dict[str, OfferingStatusDict]]
    next_period: NotRequired[dict[str, OfferingStatusDict]]
    next_token: NotRequired[str]
