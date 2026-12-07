from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_builtinfuzz import TypeBuiltinfuzzOrStr


class ScheduleRunTest(SdkBaseModel):
    type_: TypeBuiltinfuzzOrStr = Field(alias="type")
    """The test's type. Must be one of the following values: BUILTIN_FUZZ APPIUM_JAVA_JUNIT APPIUM_JAVA_TESTNG
    APPIUM_PYTHON APPIUM_NODE APPIUM_RUBY APPIUM_WEB_JAVA_JUNIT APPIUM_WEB_JAVA_TESTNG APPIUM_WEB_PYTHON APPIUM_WEB_NODE
    APPIUM_WEB_RUBY INSTRUMENTATION XCTEST XCTEST_UI"""

    test_package_arn: Optional[str] = Field(default=UNSET, alias="testPackageArn")
    """The ARN of the uploaded test to be run."""

    test_spec_arn: Optional[str] = Field(default=UNSET, alias="testSpecArn")
    """The ARN of the YAML-formatted test specification."""

    filter: Optional[str] = UNSET
    """The test's filter."""

    parameters: Optional[dict[str, str]] = UNSET
    """The test's parameters, such as test framework parameters and fixture settings. Parameters are represented by
    name-value pairs of strings. For fuzz tests (Android only): event_count: The number of events, between 1 and 10000,
    that the UI fuzz test should perform. throttle: The time, in ms, between 0 and 1000, that the UI fuzz test should
    wait between events. seed: A seed to use for randomizing the UI fuzz test. Using the same seed value between tests
    ensures identical event sequences. For Instrumentation: filter: A test filter string. Examples: Running a single
    test case: com.android.abc.Test1"""


class ScheduleRunTestDict(TypedDict):
    type_: TypeBuiltinfuzzOrStr
    test_package_arn: NotRequired[str]
    test_spec_arn: NotRequired[str]
    filter: NotRequired[str]
    parameters: NotRequired[dict[str, str]]
