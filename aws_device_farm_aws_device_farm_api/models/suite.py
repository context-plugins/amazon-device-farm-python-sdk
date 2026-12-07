from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .counters import Counters, CountersDict
from .device_minutes import DeviceMinutes, DeviceMinutesDict
from .enums.result_suite import ResultSuiteOrStr
from .enums.status_suite import StatusSuiteOrStr
from .enums.type_suite import TypeSuiteOrStr


class Suite(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The suite's ARN."""

    name: Optional[str] = UNSET
    """The suite's name."""

    type_: Optional[TypeSuiteOrStr] = Field(default=UNSET, alias="type")
    """The suite's type. Must be one of the following values: BUILTIN_FUZZ APPIUM_JAVA_JUNIT APPIUM_JAVA_TESTNG
    APPIUM_PYTHON APPIUM_NODE APPIUM_RUBY APPIUM_WEB_JAVA_JUNIT APPIUM_WEB_JAVA_TESTNG APPIUM_WEB_PYTHON APPIUM_WEB_NODE
    APPIUM_WEB_RUBY INSTRUMENTATION XCTEST XCTEST_UI"""

    created: Optional[RFC3339DateTime] = UNSET
    """When the suite was created."""

    status: Optional[StatusSuiteOrStr] = UNSET
    """The suite's status. Allowed values include: PENDING PENDING_CONCURRENCY PENDING_DEVICE PROCESSING SCHEDULING
    PREPARING RUNNING COMPLETED STOPPING"""

    result: Optional[ResultSuiteOrStr] = UNSET
    """The suite's result. Allowed values include: PENDING PASSED WARNED FAILED SKIPPED ERRORED STOPPED"""

    started: Optional[RFC3339DateTime] = UNSET
    """The suite's start time."""

    stopped: Optional[RFC3339DateTime] = UNSET
    """The suite's stop time."""

    counters: Optional[Counters] = UNSET
    message: Optional[str] = UNSET
    """A message about the suite's result."""

    device_minutes: Optional[DeviceMinutes] = Field(default=UNSET, alias="deviceMinutes")


class SuiteDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeSuiteOrStr]
    created: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusSuiteOrStr]
    result: NotRequired[ResultSuiteOrStr]
    started: NotRequired[RFC3339DateTime]
    stopped: NotRequired[RFC3339DateTime]
    counters: NotRequired[CountersDict]
    message: NotRequired[str]
    device_minutes: NotRequired[DeviceMinutesDict]
