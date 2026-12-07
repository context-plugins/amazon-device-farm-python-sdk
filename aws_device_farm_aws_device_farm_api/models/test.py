from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .counters import Counters, CountersDict
from .device_minutes import DeviceMinutes, DeviceMinutesDict
from .enums.result_test import ResultTestOrStr
from .enums.status_test import StatusTestOrStr
from .enums.type_builtinfuzz import TypeBuiltinfuzzOrStr


class Test(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The test's ARN."""

    name: Optional[str] = UNSET
    """The test's name."""

    type_: Optional[TypeBuiltinfuzzOrStr] = Field(default=UNSET, alias="type")
    """The test's type. Must be one of the following values: BUILTIN_FUZZ APPIUM_JAVA_JUNIT APPIUM_JAVA_TESTNG
    APPIUM_PYTHON APPIUM_NODE APPIUM_RUBY APPIUM_WEB_JAVA_JUNIT APPIUM_WEB_JAVA_TESTNG APPIUM_WEB_PYTHON APPIUM_WEB_NODE
    APPIUM_WEB_RUBY INSTRUMENTATION XCTEST XCTEST_UI"""

    created: Optional[RFC3339DateTime] = UNSET
    """When the test was created."""

    status: Optional[StatusTestOrStr] = UNSET
    """The test's status. Allowed values include: PENDING PENDING_CONCURRENCY PENDING_DEVICE PROCESSING SCHEDULING
    PREPARING RUNNING COMPLETED STOPPING"""

    result: Optional[ResultTestOrStr] = UNSET
    """The test's result. Allowed values include: PENDING PASSED WARNED FAILED SKIPPED ERRORED STOPPED"""

    started: Optional[RFC3339DateTime] = UNSET
    """The test's start time."""

    stopped: Optional[RFC3339DateTime] = UNSET
    """The test's stop time."""

    counters: Optional[Counters] = UNSET
    message: Optional[str] = UNSET
    """A message about the test's result."""

    device_minutes: Optional[DeviceMinutes] = Field(default=UNSET, alias="deviceMinutes")


class TestDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeBuiltinfuzzOrStr]
    created: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusTestOrStr]
    result: NotRequired[ResultTestOrStr]
    started: NotRequired[RFC3339DateTime]
    stopped: NotRequired[RFC3339DateTime]
    counters: NotRequired[CountersDict]
    message: NotRequired[str]
    device_minutes: NotRequired[DeviceMinutesDict]
