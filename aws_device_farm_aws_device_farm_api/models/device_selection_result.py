from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_filter import DeviceFilter, DeviceFilterDict


class DeviceSelectionResult(SdkBaseModel):
    filters: Optional[list[DeviceFilter]] = UNSET
    """The filters in a device selection result."""

    matched_devices_count: Optional[int] = Field(default=UNSET, alias="matchedDevicesCount")
    """The number of devices that matched the device filter selection criteria."""

    max_devices: Optional[int] = Field(default=UNSET, alias="maxDevices")
    """The maximum number of devices to be selected by a device filter and included in a test run."""


class DeviceSelectionResultDict(TypedDict):
    filters: NotRequired[list[DeviceFilterDict]]
    matched_devices_count: NotRequired[int]
    max_devices: NotRequired[int]
