from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OfferingPromotion(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the offering promotion."""

    description: Optional[str] = UNSET
    """A string that describes the offering promotion."""


class OfferingPromotionDict(TypedDict):
    id: NotRequired[str]
    description: NotRequired[str]
