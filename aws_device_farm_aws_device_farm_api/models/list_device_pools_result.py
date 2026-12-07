from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_pool import DevicePool, DevicePoolDict


class ListDevicePoolsResult(SdkBaseModel):
    device_pools: Optional[list[DevicePool]] = Field(default=UNSET, alias="devicePools")
    """Information about the device pools."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the number of items that are returned is significantly large, this is an identifier that is also returned. It
    can be used in a subsequent call to this operation to return the next set of items in the list."""


class ListDevicePoolsResultDict(TypedDict):
    device_pools: NotRequired[list[DevicePoolDict]]
    next_token: NotRequired[str]
