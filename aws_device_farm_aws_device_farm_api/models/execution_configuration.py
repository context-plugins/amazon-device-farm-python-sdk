from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExecutionConfiguration(SdkBaseModel):
    job_timeout_minutes: Optional[int] = Field(default=UNSET, alias="jobTimeoutMinutes")
    """The number of minutes a test run executes before it times out."""

    accounts_cleanup: Optional[bool] = Field(default=UNSET, alias="accountsCleanup")
    """True if account cleanup is enabled at the beginning of the test. Otherwise, false."""

    app_packages_cleanup: Optional[bool] = Field(default=UNSET, alias="appPackagesCleanup")
    """True if app package cleanup is enabled at the beginning of the test. Otherwise, false."""

    video_capture: Optional[bool] = Field(default=UNSET, alias="videoCapture")
    """Set to true to enable video capture. Otherwise, set to false. The default is true."""

    skip_app_resign: Optional[bool] = Field(default=UNSET, alias="skipAppResign")
    """When set to true, for private devices, Device Farm does not sign your app again. For public devices, Device Farm
    always signs your apps again. For more information about how Device Farm re-signs your apps, see Do you modify my
    app? in the AWS Device Farm FAQs."""


class ExecutionConfigurationDict(TypedDict):
    job_timeout_minutes: NotRequired[int]
    accounts_cleanup: NotRequired[bool]
    app_packages_cleanup: NotRequired[bool]
    video_capture: NotRequired[bool]
    skip_app_resign: NotRequired[bool]
