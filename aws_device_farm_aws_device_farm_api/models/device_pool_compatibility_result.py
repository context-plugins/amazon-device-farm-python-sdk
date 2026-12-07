from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device import Device, DeviceDict
from .incompatibility_message import IncompatibilityMessage, IncompatibilityMessageDict


class DevicePoolCompatibilityResult(SdkBaseModel):
    device: Optional[Device] = UNSET
    compatible: Optional[bool] = UNSET
    """Whether the result was compatible with the device pool."""

    incompatibility_messages: Optional[list[IncompatibilityMessage]] = Field(
        default=UNSET, alias="incompatibilityMessages"
    )
    """Information about the compatibility."""


class DevicePoolCompatibilityResultDict(TypedDict):
    device: NotRequired[DeviceDict]
    compatible: NotRequired[bool]
    incompatibility_messages: NotRequired[list[IncompatibilityMessageDict]]
