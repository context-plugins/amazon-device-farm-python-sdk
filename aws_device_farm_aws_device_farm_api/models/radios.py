from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Radios(SdkBaseModel):
    wifi: Optional[bool] = UNSET
    """True if Wi-Fi is enabled at the beginning of the test. Otherwise, false."""

    bluetooth: Optional[bool] = UNSET
    """True if Bluetooth is enabled at the beginning of the test. Otherwise, false."""

    nfc: Optional[bool] = UNSET
    """True if NFC is enabled at the beginning of the test. Otherwise, false."""

    gps: Optional[bool] = UNSET
    """True if GPS is enabled at the beginning of the test. Otherwise, false."""


class RadiosDict(TypedDict):
    wifi: NotRequired[bool]
    bluetooth: NotRequired[bool]
    nfc: NotRequired[bool]
    gps: NotRequired[bool]
