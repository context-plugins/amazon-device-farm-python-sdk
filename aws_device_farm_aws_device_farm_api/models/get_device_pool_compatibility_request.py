from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.test_type import TestTypeOrStr
from .schedule_run_configuration import ScheduleRunConfiguration, ScheduleRunConfigurationDict
from .schedule_run_test import ScheduleRunTest, ScheduleRunTestDict


class GetDevicePoolCompatibilityRequest(SdkBaseModel):
    device_pool_arn: str = Field(alias="devicePoolArn")
    """The device pool's ARN."""

    app_arn: Optional[str] = Field(default=UNSET, alias="appArn")
    """The ARN of the app that is associated with the specified device pool."""

    test_type: Optional[TestTypeOrStr] = Field(default=UNSET, alias="testType")
    """The test type for the specified device pool. Allowed values include the following: BUILTIN_FUZZ.
    APPIUM_JAVA_JUNIT. APPIUM_JAVA_TESTNG. APPIUM_PYTHON. APPIUM_NODE. APPIUM_RUBY. APPIUM_WEB_JAVA_JUNIT.
    APPIUM_WEB_JAVA_TESTNG. APPIUM_WEB_PYTHON. APPIUM_WEB_NODE. APPIUM_WEB_RUBY. INSTRUMENTATION. XCTEST. XCTEST_UI."""

    test: Optional[ScheduleRunTest] = UNSET
    configuration: Optional[ScheduleRunConfiguration] = UNSET
    project_arn: Optional[str] = Field(default=UNSET, alias="projectArn")
    """The ARN of the project for which you want to check device pool compatibility."""


class GetDevicePoolCompatibilityRequestDict(TypedDict):
    device_pool_arn: str
    app_arn: NotRequired[str]
    test_type: NotRequired[TestTypeOrStr]
    test: NotRequired[ScheduleRunTestDict]
    configuration: NotRequired[ScheduleRunConfigurationDict]
    project_arn: NotRequired[str]
