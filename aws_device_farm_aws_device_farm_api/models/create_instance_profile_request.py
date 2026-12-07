from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateInstanceProfileRequest(SdkBaseModel):
    name: str
    """The name of your instance profile."""

    description: Optional[str] = UNSET
    """The description of your instance profile."""

    package_cleanup: Optional[bool] = Field(default=UNSET, alias="packageCleanup")
    """When set to true, Device Farm removes app packages after a test run. The default value is false for private
    devices."""

    exclude_app_packages_from_cleanup: Optional[list[str]] = Field(default=UNSET, alias="excludeAppPackagesFromCleanup")
    """An array of strings that specifies the list of app packages that should not be cleaned up from the device after a
    test run. The list of packages is considered only if you set packageCleanup to true."""

    reboot_after_use: Optional[bool] = Field(default=UNSET, alias="rebootAfterUse")
    """When set to true, Device Farm reboots the instance after a test run. The default value is true."""


class CreateInstanceProfileRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    package_cleanup: NotRequired[bool]
    exclude_app_packages_from_cleanup: NotRequired[list[str]]
    reboot_after_use: NotRequired[bool]
