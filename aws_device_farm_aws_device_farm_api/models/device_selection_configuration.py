from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .device_filter import DeviceFilter, DeviceFilterDict


class DeviceSelectionConfiguration(SdkBaseModel):
    filters: list[DeviceFilter]
    """Used to dynamically select a set of devices for a test run. A filter is made up of an attribute, an operator, and
    one or more values. Attribute The aspect of a device such as platform or model used as the selection criteria in a
    device filter. Allowed values include: ARN: The Amazon Resource Name (ARN) of the device (for example,
    arn:aws:devicefarm:us-west-2::device:12345Example). PLATFORM: The device platform. Valid values are ANDROID or IOS.
    OS_VERSION: The operating system version (for example, 10.3.2). MODEL: The device model (for example, iPad 5th Gen).
    AVAILABILITY: The current availabil"""

    max_devices: int = Field(alias="maxDevices")
    """The maximum number of devices to be included in a test run."""


class DeviceSelectionConfigurationDict(TypedDict):
    filters: list[DeviceFilterDict]
    max_devices: int
