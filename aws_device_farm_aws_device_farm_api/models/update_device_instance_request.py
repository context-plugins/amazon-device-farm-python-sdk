from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateDeviceInstanceRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the device instance."""

    profile_arn: Optional[str] = Field(default=UNSET, alias="profileArn")
    """The ARN of the profile that you want to associate with the device instance."""

    labels: Optional[list[str]] = UNSET
    """An array of strings that you want to associate with the device instance."""


class UpdateDeviceInstanceRequestDict(TypedDict):
    arn: str
    profile_arn: NotRequired[str]
    labels: NotRequired[list[str]]
