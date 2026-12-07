from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_instance import DeviceInstance, DeviceInstanceDict


class UpdateDeviceInstanceResult(SdkBaseModel):
    device_instance: Optional[DeviceInstance] = Field(default=UNSET, alias="deviceInstance")


class UpdateDeviceInstanceResultDict(TypedDict):
    device_instance: NotRequired[DeviceInstanceDict]
