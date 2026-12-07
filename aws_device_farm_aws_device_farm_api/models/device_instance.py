from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_device_instance import StatusDeviceInstanceOrStr
from .instance_profile import InstanceProfile, InstanceProfileDict


class DeviceInstance(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the device instance."""

    device_arn: Optional[str] = Field(default=UNSET, alias="deviceArn")
    """The ARN of the device."""

    labels: Optional[list[str]] = UNSET
    """An array of strings that describe the device instance."""

    status: Optional[StatusDeviceInstanceOrStr] = UNSET
    """The status of the device instance. Valid values are listed here."""

    udid: Optional[str] = UNSET
    """Unique device identifier for the device instance."""

    instance_profile: Optional[InstanceProfile] = Field(default=UNSET, alias="instanceProfile")


class DeviceInstanceDict(TypedDict):
    arn: NotRequired[str]
    device_arn: NotRequired[str]
    labels: NotRequired[list[str]]
    status: NotRequired[StatusDeviceInstanceOrStr]
    udid: NotRequired[str]
    instance_profile: NotRequired[InstanceProfileDict]
