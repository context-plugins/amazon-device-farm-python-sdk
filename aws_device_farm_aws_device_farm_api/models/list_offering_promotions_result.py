from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .offering_promotion import OfferingPromotion, OfferingPromotionDict


class ListOfferingPromotionsResult(SdkBaseModel):
    offering_promotions: Optional[list[OfferingPromotion]] = Field(default=UNSET, alias="offeringPromotions")
    """Information about the offering promotions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier to be used in the next call to this operation, to return the next set of items in the list."""


class ListOfferingPromotionsResultDict(TypedDict):
    offering_promotions: NotRequired[list[OfferingPromotionDict]]
    next_token: NotRequired[str]
