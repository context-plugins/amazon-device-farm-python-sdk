from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateInstanceProfileRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the instance profile."""

    name: Optional[str] = UNSET
    """The updated name for your instance profile."""

    description: Optional[str] = UNSET
    """The updated description for your instance profile."""

    package_cleanup: Optional[bool] = Field(default=UNSET, alias="packageCleanup")
    """The updated choice for whether you want to specify package cleanup. The default value is false for private
    devices."""

    exclude_app_packages_from_cleanup: Optional[list[str]] = Field(default=UNSET, alias="excludeAppPackagesFromCleanup")
    """An array of strings that specifies the list of app packages that should not be cleaned up from the device after a
    test run is over. The list of packages is only considered if you set packageCleanup to true."""

    reboot_after_use: Optional[bool] = Field(default=UNSET, alias="rebootAfterUse")
    """The updated choice for whether you want to reboot the device after use. The default value is true."""


class UpdateInstanceProfileRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    package_cleanup: NotRequired[bool]
    exclude_app_packages_from_cleanup: NotRequired[list[str]]
    reboot_after_use: NotRequired[bool]
