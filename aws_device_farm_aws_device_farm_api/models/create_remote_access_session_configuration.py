from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_proxy import DeviceProxy, DeviceProxyDict
from .enums.billing_method import BillingMethodOrStr


class CreateRemoteAccessSessionConfiguration(SdkBaseModel):
    auxiliary_apps: Optional[list[str]] = Field(default=UNSET, alias="auxiliaryApps")
    """A list of upload ARNs for app packages to be installed onto your device. (Maximum 3)"""

    billing_method: Optional[BillingMethodOrStr] = Field(default=UNSET, alias="billingMethod")
    """The billing method for the remote access session."""

    vpce_configuration_arns: Optional[list[str]] = Field(default=UNSET, alias="vpceConfigurationArns")
    """An array of ARNs included in the VPC endpoint configuration."""

    device_proxy: Optional[DeviceProxy] = Field(default=UNSET, alias="deviceProxy")
    parameters: Optional[dict[str, str]] = UNSET
    """The name-value string pairs that specify additional settings for the remote access session. appium:version: The
    major version of the Appium server to use for the session (for example, 2 or 3). The service might reject the
    selected version if it is not available for the selected device."""


class CreateRemoteAccessSessionConfigurationDict(TypedDict):
    auxiliary_apps: NotRequired[list[str]]
    billing_method: NotRequired[BillingMethodOrStr]
    vpce_configuration_arns: NotRequired[list[str]]
    device_proxy: NotRequired[DeviceProxyDict]
    parameters: NotRequired[dict[str, str]]
