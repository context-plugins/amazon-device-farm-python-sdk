from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeviceMinutes(SdkBaseModel):
    total: Optional[float] = UNSET
    """When specified, represents the total minutes used by the resource to run tests."""

    metered: Optional[float] = UNSET
    """When specified, represents only the sum of metered minutes used by the resource to run tests."""

    unmetered: Optional[float] = UNSET
    """When specified, represents only the sum of unmetered minutes used by the resource to run tests."""


class DeviceMinutesDict(TypedDict):
    total: NotRequired[float]
    metered: NotRequired[float]
    unmetered: NotRequired[float]
