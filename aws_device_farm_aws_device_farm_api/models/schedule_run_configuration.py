from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_artifact_paths import CustomerArtifactPaths, CustomerArtifactPathsDict
from .device_proxy import DeviceProxy, DeviceProxyDict
from .enums.billing_method_schedule_run_configuration import BillingMethodScheduleRunConfigurationOrStr
from .enums.insights_type import InsightsTypeOrStr
from .environment_variable import EnvironmentVariable, EnvironmentVariableDict
from .location import Location, LocationDict
from .radios import Radios, RadiosDict


class ScheduleRunConfiguration(SdkBaseModel):
    extra_data_package_arn: Optional[str] = Field(default=UNSET, alias="extraDataPackageArn")
    """The ARN of the extra data for the run. The extra data is a .zip file that AWS Device Farm extracts to external
    data for Android or the app's sandbox for iOS."""

    network_profile_arn: Optional[str] = Field(default=UNSET, alias="networkProfileArn")
    """Reserved for internal use."""

    locale: Optional[str] = UNSET
    """Information about the locale that is used for the run."""

    location: Optional[Location] = UNSET
    vpce_configuration_arns: Optional[list[str]] = Field(default=UNSET, alias="vpceConfigurationArns")
    """An array of ARNs for your VPC endpoint configurations."""

    device_proxy: Optional[DeviceProxy] = Field(default=UNSET, alias="deviceProxy")
    customer_artifact_paths: Optional[CustomerArtifactPaths] = Field(default=UNSET, alias="customerArtifactPaths")
    radios: Optional[Radios] = UNSET
    auxiliary_apps: Optional[list[str]] = Field(default=UNSET, alias="auxiliaryApps")
    """A list of upload ARNs for app packages to be installed with your app."""

    billing_method: Optional[BillingMethodScheduleRunConfigurationOrStr] = Field(default=UNSET, alias="billingMethod")
    """Specifies the billing method for a test run: metered or unmetered. If the parameter is not specified, the default
    value is metered. If you have purchased unmetered device slots, you must set this parameter to unmetered to make use
    of them. Otherwise, your run counts against your metered time."""

    environment_variables: Optional[list[EnvironmentVariable]] = Field(default=UNSET, alias="environmentVariables")
    """Environment variables associated with the run."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """An IAM role to be assumed by the test host for the run."""

    insights_types: Optional[list[InsightsTypeOrStr]] = Field(default=UNSET, alias="insightsTypes")
    """The types of insights to generate for a run. If you do not specify a value, the default is TEST_REPORT for runs
    that support insights. Specify NONE if you do not want the service to generate insights for the run. You cannot
    combine NONE with any other value. Insights are supported for custom mode runs of all test types except Appium Ruby
    and Appium Web Ruby."""


class ScheduleRunConfigurationDict(TypedDict):
    extra_data_package_arn: NotRequired[str]
    network_profile_arn: NotRequired[str]
    locale: NotRequired[str]
    location: NotRequired[LocationDict]
    vpce_configuration_arns: NotRequired[list[str]]
    device_proxy: NotRequired[DeviceProxyDict]
    customer_artifact_paths: NotRequired[CustomerArtifactPathsDict]
    radios: NotRequired[RadiosDict]
    auxiliary_apps: NotRequired[list[str]]
    billing_method: NotRequired[BillingMethodScheduleRunConfigurationOrStr]
    environment_variables: NotRequired[list[EnvironmentVariableDict]]
    execution_role_arn: NotRequired[str]
    insights_types: NotRequired[list[InsightsTypeOrStr]]
