from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_pool_compatibility_result import DevicePoolCompatibilityResult, DevicePoolCompatibilityResultDict


class GetDevicePoolCompatibilityResult(SdkBaseModel):
    compatible_devices: Optional[list[DevicePoolCompatibilityResult]] = Field(default=UNSET, alias="compatibleDevices")
    """Information about compatible devices."""

    incompatible_devices: Optional[list[DevicePoolCompatibilityResult]] = Field(
        default=UNSET, alias="incompatibleDevices"
    )
    """Information about incompatible devices."""


class GetDevicePoolCompatibilityResultDict(TypedDict):
    compatible_devices: NotRequired[list[DevicePoolCompatibilityResultDict]]
    incompatible_devices: NotRequired[list[DevicePoolCompatibilityResultDict]]
