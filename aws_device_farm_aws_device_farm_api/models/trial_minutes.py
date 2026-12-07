from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrialMinutes(SdkBaseModel):
    total: Optional[float] = UNSET
    """The total number of free trial minutes that the account started with."""

    remaining: Optional[float] = UNSET
    """The number of free trial minutes remaining in the account."""


class TrialMinutesDict(TypedDict):
    total: NotRequired[float]
    remaining: NotRequired[float]
