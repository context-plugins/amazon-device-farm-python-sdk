from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.frequency import FrequencyOrStr
from .monetary_amount import MonetaryAmount, MonetaryAmountDict


class RecurringCharge(SdkBaseModel):
    cost: Optional[MonetaryAmount] = UNSET
    frequency: Optional[FrequencyOrStr] = UNSET
    """The frequency in which charges recur."""


class RecurringChargeDict(TypedDict):
    cost: NotRequired[MonetaryAmountDict]
    frequency: NotRequired[FrequencyOrStr]
