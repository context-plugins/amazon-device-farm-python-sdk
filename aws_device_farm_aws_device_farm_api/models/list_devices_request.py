from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_filter import DeviceFilter, DeviceFilterDict


class ListDevicesRequest(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the project."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""

    filters: Optional[list[DeviceFilter]] = UNSET
    """Used to select a set of devices. A filter is made up of an attribute, an operator, and one or more values.
    Attribute: The aspect of a device such as platform or model used as the selection criteria in a device filter.
    Allowed values include: ARN: The Amazon Resource Name (ARN) of the device (for example,
    arn:aws:devicefarm:us-west-2::device:12345Example). PLATFORM: The device platform. Valid values are ANDROID or IOS.
    OS_VERSION: The operating system version (for example, 10.3.2). MODEL: The device model (for example, iPad 5th Gen).
    AVAILABILITY: The current availability of the device. Valid v"""


class ListDevicesRequestDict(TypedDict):
    arn: NotRequired[str]
    next_token: NotRequired[str]
    filters: NotRequired[list[DeviceFilterDict]]
