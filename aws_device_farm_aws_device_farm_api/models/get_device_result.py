from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device import Device, DeviceDict


class GetDeviceResult(SdkBaseModel):
    device: Optional[Device] = UNSET


class GetDeviceResultDict(TypedDict):
    device: NotRequired[DeviceDict]
