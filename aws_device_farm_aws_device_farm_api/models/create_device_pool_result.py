from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_pool import DevicePool, DevicePoolDict


class CreateDevicePoolResult(SdkBaseModel):
    device_pool: Optional[DevicePool] = Field(default=UNSET, alias="devicePool")


class CreateDevicePoolResultDict(TypedDict):
    device_pool: NotRequired[DevicePoolDict]
