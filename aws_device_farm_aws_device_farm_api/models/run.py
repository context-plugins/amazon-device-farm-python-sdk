from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .counters import Counters, CountersDict
from .customer_artifact_paths import CustomerArtifactPaths, CustomerArtifactPathsDict
from .device_minutes import DeviceMinutes, DeviceMinutesDict
from .device_proxy import DeviceProxy, DeviceProxyDict
from .device_selection_result import DeviceSelectionResult, DeviceSelectionResultDict
from .enums.billing_method_run import BillingMethodRunOrStr
from .enums.insights_type import InsightsTypeOrStr
from .enums.platform_run import PlatformRunOrStr
from .enums.result_code import ResultCodeOrStr
from .enums.result_run import ResultRunOrStr
from .enums.status_run import StatusRunOrStr
from .enums.type_run import TypeRunOrStr
from .environment_variable import EnvironmentVariable, EnvironmentVariableDict
from .location import Location, LocationDict
from .network_profile import NetworkProfile, NetworkProfileDict
from .radios import Radios, RadiosDict
from .run_insights import RunInsights, RunInsightsDict
from .vpc_config import VpcConfig, VpcConfigDict


class Run(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The run's ARN."""

    name: Optional[str] = UNSET
    """The run's name."""

    type_: Optional[TypeRunOrStr] = Field(default=UNSET, alias="type")
    """The run's type. Must be one of the following values: BUILTIN_FUZZ APPIUM_JAVA_JUNIT APPIUM_JAVA_TESTNG
    APPIUM_PYTHON APPIUM_NODE APPIUM_RUBY APPIUM_WEB_JAVA_JUNIT APPIUM_WEB_JAVA_TESTNG APPIUM_WEB_PYTHON APPIUM_WEB_NODE
    APPIUM_WEB_RUBY INSTRUMENTATION XCTEST XCTEST_UI"""

    platform: Optional[PlatformRunOrStr] = UNSET
    """The run's platform. Allowed values include: ANDROID IOS"""

    created: Optional[RFC3339DateTime] = UNSET
    """When the run was created."""

    status: Optional[StatusRunOrStr] = UNSET
    """The run's status. Allowed values include: PENDING PENDING_CONCURRENCY PENDING_DEVICE PROCESSING SCHEDULING
    PREPARING RUNNING COMPLETED STOPPING"""

    result: Optional[ResultRunOrStr] = UNSET
    """The run's result. Allowed values include: PENDING PASSED WARNED FAILED SKIPPED ERRORED STOPPED"""

    started: Optional[RFC3339DateTime] = UNSET
    """The run's start time."""

    stopped: Optional[RFC3339DateTime] = UNSET
    """The run's stop time."""

    counters: Optional[Counters] = UNSET
    message: Optional[str] = UNSET
    """A message about the run's result."""

    total_jobs: Optional[int] = Field(default=UNSET, alias="totalJobs")
    """The total number of jobs for the run."""

    completed_jobs: Optional[int] = Field(default=UNSET, alias="completedJobs")
    """The total number of completed jobs."""

    billing_method: Optional[BillingMethodRunOrStr] = Field(default=UNSET, alias="billingMethod")
    """Specifies the billing method for a test run: metered or unmetered. If the parameter is not specified, the default
    value is metered. If you have unmetered device slots, you must set this to unmetered to use them. Otherwise, the run
    is counted toward metered device minutes."""

    device_minutes: Optional[DeviceMinutes] = Field(default=UNSET, alias="deviceMinutes")
    network_profile: Optional[NetworkProfile] = Field(default=UNSET, alias="networkProfile")
    device_proxy: Optional[DeviceProxy] = Field(default=UNSET, alias="deviceProxy")
    parsing_result_url: Optional[str] = Field(default=UNSET, alias="parsingResultUrl")
    """Read-only URL for an object in an S3 bucket where you can get the parsing results of the test package. If the
    test package doesn't parse, the reason why it doesn't parse appears in the file that this URL points to."""

    result_code: Optional[ResultCodeOrStr] = Field(default=UNSET, alias="resultCode")
    """Supporting field for the result field. Set only if result is SKIPPED. PARSING_FAILED if the result is skipped
    because of test package parsing failure."""

    seed: Optional[int] = UNSET
    """For fuzz tests, this is a seed to use for randomizing the UI fuzz test. Using the same seed value between tests
    ensures identical event sequences."""

    app_upload: Optional[str] = Field(default=UNSET, alias="appUpload")
    """An app to upload or that has been uploaded."""

    event_count: Optional[int] = Field(default=UNSET, alias="eventCount")
    """For fuzz tests, this is the number of events, between 1 and 10000, that the UI fuzz test should perform."""

    job_timeout_minutes: Optional[int] = Field(default=UNSET, alias="jobTimeoutMinutes")
    """The number of minutes the job executes before it times out."""

    device_pool_arn: Optional[str] = Field(default=UNSET, alias="devicePoolArn")
    """The ARN of the device pool for the run."""

    locale: Optional[str] = UNSET
    """Information about the locale that is used for the run."""

    radios: Optional[Radios] = UNSET
    location: Optional[Location] = UNSET
    customer_artifact_paths: Optional[CustomerArtifactPaths] = Field(default=UNSET, alias="customerArtifactPaths")
    web_url: Optional[str] = Field(default=UNSET, alias="webUrl")
    """The Device Farm console URL for the recording of the run."""

    skip_app_resign: Optional[bool] = Field(default=UNSET, alias="skipAppResign")
    """When set to true, for private devices, Device Farm does not sign your app again. For public devices, Device Farm
    always signs your apps again. For more information about how Device Farm re-signs your apps, see Do you modify my
    app? in the AWS Device Farm FAQs."""

    test_spec_arn: Optional[str] = Field(default=UNSET, alias="testSpecArn")
    """The ARN of the YAML-formatted test specification for the run."""

    test_package_arn: Optional[str] = Field(default=UNSET, alias="testPackageArn")
    """The ARN of the test package the run was scheduled with. This field is not returned for test types that do not use
    a test package, such as BUILTIN_FUZZ."""

    device_selection_result: Optional[DeviceSelectionResult] = Field(default=UNSET, alias="deviceSelectionResult")
    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="vpcConfig")
    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The IAM role associated with the run."""

    environment_variables: Optional[list[EnvironmentVariable]] = Field(default=UNSET, alias="environmentVariables")
    """Environment variables associated with the run."""

    insights_types: Optional[list[InsightsTypeOrStr]] = Field(default=UNSET, alias="insightsTypes")
    """The types of insights requested for the run."""

    insights: Optional[RunInsights] = UNSET


class RunDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeRunOrStr]
    platform: NotRequired[PlatformRunOrStr]
    created: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusRunOrStr]
    result: NotRequired[ResultRunOrStr]
    started: NotRequired[RFC3339DateTime]
    stopped: NotRequired[RFC3339DateTime]
    counters: NotRequired[CountersDict]
    message: NotRequired[str]
    total_jobs: NotRequired[int]
    completed_jobs: NotRequired[int]
    billing_method: NotRequired[BillingMethodRunOrStr]
    device_minutes: NotRequired[DeviceMinutesDict]
    network_profile: NotRequired[NetworkProfileDict]
    device_proxy: NotRequired[DeviceProxyDict]
    parsing_result_url: NotRequired[str]
    result_code: NotRequired[ResultCodeOrStr]
    seed: NotRequired[int]
    app_upload: NotRequired[str]
    event_count: NotRequired[int]
    job_timeout_minutes: NotRequired[int]
    device_pool_arn: NotRequired[str]
    locale: NotRequired[str]
    radios: NotRequired[RadiosDict]
    location: NotRequired[LocationDict]
    customer_artifact_paths: NotRequired[CustomerArtifactPathsDict]
    web_url: NotRequired[str]
    skip_app_resign: NotRequired[bool]
    test_spec_arn: NotRequired[str]
    test_package_arn: NotRequired[str]
    device_selection_result: NotRequired[DeviceSelectionResultDict]
    vpc_config: NotRequired[VpcConfigDict]
    execution_role_arn: NotRequired[str]
    environment_variables: NotRequired[list[EnvironmentVariableDict]]
    insights_types: NotRequired[list[InsightsTypeOrStr]]
    insights: NotRequired[RunInsightsDict]
