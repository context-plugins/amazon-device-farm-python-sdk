from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobReportMetrics(SdkBaseModel):
    jobs_total: Optional[int] = Field(default=UNSET, alias="jobsTotal")
    """The total number of jobs in the run."""

    jobs_passed: Optional[int] = Field(default=UNSET, alias="jobsPassed")
    """The number of jobs that passed."""

    jobs_failed: Optional[int] = Field(default=UNSET, alias="jobsFailed")
    """The number of jobs that failed."""

    jobs_skipped: Optional[int] = Field(default=UNSET, alias="jobsSkipped")
    """The number of jobs that were skipped."""

    jobs_errored: Optional[int] = Field(default=UNSET, alias="jobsErrored")
    """The number of jobs that errored."""

    jobs_stopped: Optional[int] = Field(default=UNSET, alias="jobsStopped")
    """The number of jobs that were stopped."""

    jobs_passed_percentage: Optional[float] = Field(default=UNSET, alias="jobsPassedPercentage")
    """The percentage of jobs that passed."""

    total_job_execution_duration_seconds: Optional[float] = Field(
        default=UNSET, alias="totalJobExecutionDurationSeconds"
    )
    """The total execution duration of all jobs in the run, in seconds."""

    average_job_execution_duration_seconds: Optional[float] = Field(
        default=UNSET, alias="averageJobExecutionDurationSeconds"
    )
    """The average execution duration of jobs in the run, in seconds."""

    median_job_execution_duration_seconds: Optional[float] = Field(
        default=UNSET, alias="medianJobExecutionDurationSeconds"
    )
    """The median execution duration of jobs in the run, in seconds."""


class JobReportMetricsDict(TypedDict):
    jobs_total: NotRequired[int]
    jobs_passed: NotRequired[int]
    jobs_failed: NotRequired[int]
    jobs_skipped: NotRequired[int]
    jobs_errored: NotRequired[int]
    jobs_stopped: NotRequired[int]
    jobs_passed_percentage: NotRequired[float]
    total_job_execution_duration_seconds: NotRequired[float]
    average_job_execution_duration_seconds: NotRequired[float]
    median_job_execution_duration_seconds: NotRequired[float]
