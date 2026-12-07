from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RenewOfferingRequest(SdkBaseModel):
    offering_id: str = Field(alias="offeringId")
    """The ID of a request to renew an offering."""

    quantity: int
    """The quantity requested in an offering renewal."""


class RenewOfferingRequestDict(TypedDict):
    offering_id: str
    quantity: int
