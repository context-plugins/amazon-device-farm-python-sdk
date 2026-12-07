from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_pool import DevicePool, DevicePoolDict


class GetDevicePoolResult(SdkBaseModel):
    device_pool: Optional[DevicePool] = Field(default=UNSET, alias="devicePool")


class GetDevicePoolResultDict(TypedDict):
    device_pool: NotRequired[DevicePoolDict]
