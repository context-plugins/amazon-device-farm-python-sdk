from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .offering_transaction import OfferingTransaction, OfferingTransactionDict


class ListOfferingTransactionsResult(SdkBaseModel):
    offering_transactions: Optional[list[OfferingTransaction]] = Field(default=UNSET, alias="offeringTransactions")
    """The audit log of subscriptions you have purchased and modified through AWS Device Farm."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class ListOfferingTransactionsResultDict(TypedDict):
    offering_transactions: NotRequired[list[OfferingTransactionDict]]
    next_token: NotRequired[str]
