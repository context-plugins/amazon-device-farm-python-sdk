from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_report_metrics import JobReportMetrics, JobReportMetricsDict


class JobReport(SdkBaseModel):
    message: Optional[str] = UNSET
    """A message associated with the job report."""

    metrics: Optional[JobReportMetrics] = UNSET
    job_details_url: Optional[str] = Field(default=UNSET, alias="jobDetailsUrl")
    """A URL to the detailed job results."""


class JobReportDict(TypedDict):
    message: NotRequired[str]
    metrics: NotRequired[JobReportMetricsDict]
    job_details_url: NotRequired[str]
