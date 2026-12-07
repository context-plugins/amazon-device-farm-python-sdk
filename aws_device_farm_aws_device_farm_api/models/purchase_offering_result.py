from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .offering_transaction import OfferingTransaction, OfferingTransactionDict


class PurchaseOfferingResult(SdkBaseModel):
    offering_transaction: Optional[OfferingTransaction] = Field(default=UNSET, alias="offeringTransaction")


class PurchaseOfferingResultDict(TypedDict):
    offering_transaction: NotRequired[OfferingTransactionDict]
