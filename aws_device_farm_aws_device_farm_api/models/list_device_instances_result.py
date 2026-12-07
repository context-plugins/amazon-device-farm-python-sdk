from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_instance import DeviceInstance, DeviceInstanceDict


class ListDeviceInstancesResult(SdkBaseModel):
    device_instances: Optional[list[DeviceInstance]] = Field(default=UNSET, alias="deviceInstances")
    """An object that contains information about your device instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that can be used in the next call to this operation to return the next set of items in the list."""


class ListDeviceInstancesResultDict(TypedDict):
    device_instances: NotRequired[list[DeviceInstanceDict]]
    next_token: NotRequired[str]
