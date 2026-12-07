from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .counters import Counters, CountersDict
from .device import Device, DeviceDict
from .device_minutes import DeviceMinutes, DeviceMinutesDict
from .enums.result_job import ResultJobOrStr
from .enums.status_job import StatusJobOrStr
from .enums.type_job import TypeJobOrStr
from .job_insights import JobInsights, JobInsightsDict


class Job(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The job's ARN."""

    name: Optional[str] = UNSET
    """The job's name."""

    type_: Optional[TypeJobOrStr] = Field(default=UNSET, alias="type")
    """The job's type. Allowed values include the following: BUILTIN_FUZZ APPIUM_JAVA_JUNIT APPIUM_JAVA_TESTNG
    APPIUM_PYTHON APPIUM_NODE APPIUM_RUBY APPIUM_WEB_JAVA_JUNIT APPIUM_WEB_JAVA_TESTNG APPIUM_WEB_PYTHON APPIUM_WEB_NODE
    APPIUM_WEB_RUBY INSTRUMENTATION XCTEST XCTEST_UI"""

    created: Optional[RFC3339DateTime] = UNSET
    """When the job was created."""

    status: Optional[StatusJobOrStr] = UNSET
    """The job's status. Allowed values include: PENDING PENDING_CONCURRENCY PENDING_DEVICE PROCESSING SCHEDULING
    PREPARING RUNNING COMPLETED STOPPING"""

    result: Optional[ResultJobOrStr] = UNSET
    """The job's result. Allowed values include: PENDING PASSED WARNED FAILED SKIPPED ERRORED STOPPED"""

    started: Optional[RFC3339DateTime] = UNSET
    """The job's start time."""

    stopped: Optional[RFC3339DateTime] = UNSET
    """The job's stop time."""

    counters: Optional[Counters] = UNSET
    message: Optional[str] = UNSET
    """A message about the job's result."""

    device: Optional[Device] = UNSET
    instance_arn: Optional[str] = Field(default=UNSET, alias="instanceArn")
    """The ARN of the instance."""

    device_minutes: Optional[DeviceMinutes] = Field(default=UNSET, alias="deviceMinutes")
    video_endpoint: Optional[str] = Field(default=UNSET, alias="videoEndpoint")
    """The endpoint for streaming device video."""

    video_capture: Optional[bool] = Field(default=UNSET, alias="videoCapture")
    """This value is set to true if video capture is enabled. Otherwise, it is set to false."""

    insights: Optional[JobInsights] = UNSET


class JobDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeJobOrStr]
    created: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusJobOrStr]
    result: NotRequired[ResultJobOrStr]
    started: NotRequired[RFC3339DateTime]
    stopped: NotRequired[RFC3339DateTime]
    counters: NotRequired[CountersDict]
    message: NotRequired[str]
    device: NotRequired[DeviceDict]
    instance_arn: NotRequired[str]
    device_minutes: NotRequired[DeviceMinutesDict]
    video_endpoint: NotRequired[str]
    video_capture: NotRequired[bool]
    insights: NotRequired[JobInsightsDict]
