from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device import Device, DeviceDict


class ListDevicesResult(SdkBaseModel):
    devices: Optional[list[Device]] = UNSET
    """Information about the devices."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the number of items that are returned is significantly large, this is an identifier that is also returned. It
    can be used in a subsequent call to this operation to return the next set of items in the list."""


class ListDevicesResultDict(TypedDict):
    devices: NotRequired[list[DeviceDict]]
    next_token: NotRequired[str]
