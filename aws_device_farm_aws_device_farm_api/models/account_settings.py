from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trial_minutes import TrialMinutes, TrialMinutesDict


class AccountSettings(SdkBaseModel):
    aws_account_number: Optional[str] = Field(default=UNSET, alias="awsAccountNumber")
    """The AWS account number specified in the AccountSettings container."""

    unmetered_devices: Optional[dict[str, int]] = Field(default=UNSET, alias="unmeteredDevices")
    """Returns the unmetered devices you have purchased or want to purchase."""

    unmetered_remote_access_devices: Optional[dict[str, int]] = Field(
        default=UNSET, alias="unmeteredRemoteAccessDevices"
    )
    """Returns the unmetered remote access devices you have purchased or want to purchase."""

    max_job_timeout_minutes: Optional[int] = Field(default=UNSET, alias="maxJobTimeoutMinutes")
    """The maximum number of minutes a test run executes before it times out."""

    trial_minutes: Optional[TrialMinutes] = Field(default=UNSET, alias="trialMinutes")
    max_slots: Optional[dict[str, int]] = Field(default=UNSET, alias="maxSlots")
    """The maximum number of device slots that the AWS account can purchase. Each maximum is expressed as an
    offering-id:number pair, where the offering-id represents one of the IDs returned by the ListOfferings command."""

    default_job_timeout_minutes: Optional[int] = Field(default=UNSET, alias="defaultJobTimeoutMinutes")
    """The default number of minutes (at the account level) a test run executes before it times out. The default value
    is 150 minutes."""

    skip_app_resign: Optional[bool] = Field(default=UNSET, alias="skipAppResign")
    """When set to true, for private devices, Device Farm does not sign your app again. For public devices, Device Farm
    always signs your apps again. For more information about how Device Farm re-signs your apps, see Do you modify my
    app? in the AWS Device Farm FAQs."""


class AccountSettingsDict(TypedDict):
    aws_account_number: NotRequired[str]
    unmetered_devices: NotRequired[dict[str, int]]
    unmetered_remote_access_devices: NotRequired[dict[str, int]]
    max_job_timeout_minutes: NotRequired[int]
    trial_minutes: NotRequired[TrialMinutesDict]
    max_slots: NotRequired[dict[str, int]]
    default_job_timeout_minutes: NotRequired[int]
    skip_app_resign: NotRequired[bool]
