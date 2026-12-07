from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceProfile(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the instance profile."""

    package_cleanup: Optional[bool] = Field(default=UNSET, alias="packageCleanup")
    """When set to true, Device Farm removes app packages after a test run. The default value is false for private
    devices."""

    exclude_app_packages_from_cleanup: Optional[list[str]] = Field(default=UNSET, alias="excludeAppPackagesFromCleanup")
    """An array of strings containing the list of app packages that should not be cleaned up from the device after a
    test run completes. The list of packages is considered only if you set packageCleanup to true."""

    reboot_after_use: Optional[bool] = Field(default=UNSET, alias="rebootAfterUse")
    """When set to true, Device Farm reboots the instance after a test run. The default value is true."""

    name: Optional[str] = UNSET
    """The name of the instance profile."""

    description: Optional[str] = UNSET
    """The description of the instance profile."""


class InstanceProfileDict(TypedDict):
    arn: NotRequired[str]
    package_cleanup: NotRequired[bool]
    exclude_app_packages_from_cleanup: NotRequired[list[str]]
    reboot_after_use: NotRequired[bool]
    name: NotRequired[str]
    description: NotRequired[str]
