from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PurchaseOfferingRequest(SdkBaseModel):
    offering_id: str = Field(alias="offeringId")
    """The ID of the offering."""

    quantity: int
    """The number of device slots to purchase in an offering request."""

    offering_promotion_id: Optional[str] = Field(default=UNSET, alias="offeringPromotionId")
    """The ID of the offering promotion to be applied to the purchase."""


class PurchaseOfferingRequestDict(TypedDict):
    offering_id: str
    quantity: int
    offering_promotion_id: NotRequired[str]
