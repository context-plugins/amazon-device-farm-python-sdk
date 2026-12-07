from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Counters(SdkBaseModel):
    total: Optional[int] = UNSET
    """The total number of entities."""

    passed: Optional[int] = UNSET
    """The number of passed entities."""

    failed: Optional[int] = UNSET
    """The number of failed entities."""

    warned: Optional[int] = UNSET
    """The number of warned entities."""

    errored: Optional[int] = UNSET
    """The number of errored entities."""

    stopped: Optional[int] = UNSET
    """The number of stopped entities."""

    skipped: Optional[int] = UNSET
    """The number of skipped entities."""


class CountersDict(TypedDict):
    total: NotRequired[int]
    passed: NotRequired[int]
    failed: NotRequired[int]
    warned: NotRequired[int]
    errored: NotRequired[int]
    stopped: NotRequired[int]
    skipped: NotRequired[int]
