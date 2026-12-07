from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .monetary_amount import MonetaryAmount, MonetaryAmountDict
from .offering_status import OfferingStatus, OfferingStatusDict


class OfferingTransaction(SdkBaseModel):
    offering_status: Optional[OfferingStatus] = Field(default=UNSET, alias="offeringStatus")
    transaction_id: Optional[str] = Field(default=UNSET, alias="transactionId")
    """The transaction ID of the offering transaction."""

    offering_promotion_id: Optional[str] = Field(default=UNSET, alias="offeringPromotionId")
    """The ID that corresponds to a device offering promotion."""

    created_on: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdOn")
    """The date on which an offering transaction was created."""

    cost: Optional[MonetaryAmount] = UNSET


class OfferingTransactionDict(TypedDict):
    offering_status: NotRequired[OfferingStatusDict]
    transaction_id: NotRequired[str]
    offering_promotion_id: NotRequired[str]
    created_on: NotRequired[RFC3339DateTime]
    cost: NotRequired[MonetaryAmountDict]
