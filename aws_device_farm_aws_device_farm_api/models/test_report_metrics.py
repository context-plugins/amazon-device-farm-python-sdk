from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestReportMetrics(SdkBaseModel):
    tests_total: Optional[int] = Field(default=UNSET, alias="testsTotal")
    """The total number of tests in the job."""

    tests_passed: Optional[int] = Field(default=UNSET, alias="testsPassed")
    """The number of tests that passed."""

    tests_failed: Optional[int] = Field(default=UNSET, alias="testsFailed")
    """The number of tests that failed."""

    tests_skipped: Optional[int] = Field(default=UNSET, alias="testsSkipped")
    """The number of tests that were skipped."""

    tests_errored: Optional[int] = Field(default=UNSET, alias="testsErrored")
    """The number of tests that errored."""

    tests_other: Optional[int] = Field(default=UNSET, alias="testsOther")
    """The number of tests with other result types."""

    tests_passed_percentage: Optional[float] = Field(default=UNSET, alias="testsPassedPercentage")
    """The percentage of tests that passed."""

    total_test_execution_duration_seconds: Optional[float] = Field(
        default=UNSET, alias="totalTestExecutionDurationSeconds"
    )
    """The total execution duration of all tests in the job, in seconds."""

    median_test_execution_duration_seconds: Optional[float] = Field(
        default=UNSET, alias="medianTestExecutionDurationSeconds"
    )
    """The median execution duration of tests in the job, in seconds."""


class TestReportMetricsDict(TypedDict):
    tests_total: NotRequired[int]
    tests_passed: NotRequired[int]
    tests_failed: NotRequired[int]
    tests_skipped: NotRequired[int]
    tests_errored: NotRequired[int]
    tests_other: NotRequired[int]
    tests_passed_percentage: NotRequired[float]
    total_test_execution_duration_seconds: NotRequired[float]
    median_test_execution_duration_seconds: NotRequired[float]
