from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule import Rule, RuleDict


class CreateDevicePoolRequest(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    """The ARN of the project for the device pool."""

    name: str
    """The device pool's name."""

    description: Optional[str] = UNSET
    """The device pool's description."""

    rules: list[Rule]
    """The device pool's rules."""

    max_devices: Optional[int] = Field(default=UNSET, alias="maxDevices")
    """The number of devices that Device Farm can add to your device pool. Device Farm adds devices that are available
    and meet the criteria that you assign for the rules parameter. Depending on how many devices meet these constraints,
    your device pool might contain fewer devices than the value for this parameter. By specifying the maximum number of
    devices, you can control the costs that you incur by running tests."""


class CreateDevicePoolRequestDict(TypedDict):
    project_arn: str
    name: str
    description: NotRequired[str]
    rules: list[RuleDict]
    max_devices: NotRequired[int]
