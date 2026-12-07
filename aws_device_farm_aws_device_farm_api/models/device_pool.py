from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_device_pool import TypeDevicePoolOrStr
from .rule import Rule, RuleDict


class DevicePool(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The device pool's ARN."""

    name: Optional[str] = UNSET
    """The device pool's name."""

    description: Optional[str] = UNSET
    """The device pool's description."""

    type_: Optional[TypeDevicePoolOrStr] = Field(default=UNSET, alias="type")
    """The device pool's type. Allowed values include: CURATED: A device pool that is created and managed by AWS Device
    Farm. PRIVATE: A device pool that is created and managed by the device pool developer."""

    rules: Optional[list[Rule]] = UNSET
    """Information about the device pool's rules."""

    max_devices: Optional[int] = Field(default=UNSET, alias="maxDevices")
    """The number of devices that Device Farm can add to your device pool. Device Farm adds devices that are available
    and meet the criteria that you assign for the rules parameter. Depending on how many devices meet these constraints,
    your device pool might contain fewer devices than the value for this parameter. By specifying the maximum number of
    devices, you can control the costs that you incur by running tests."""


class DevicePoolDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    type_: NotRequired[TypeDevicePoolOrStr]
    rules: NotRequired[list[RuleDict]]
    max_devices: NotRequired[int]
