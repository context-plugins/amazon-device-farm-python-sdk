from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_code import CurrencyCodeOrStr


class MonetaryAmount(SdkBaseModel):
    amount: Optional[float] = UNSET
    """The numerical amount of an offering or transaction."""

    currency_code: Optional[CurrencyCodeOrStr] = Field(default=UNSET, alias="currencyCode")
    """The currency code of a monetary amount. For example, USD means U.S. dollars."""


class MonetaryAmountDict(TypedDict):
    amount: NotRequired[float]
    currency_code: NotRequired[CurrencyCodeOrStr]
