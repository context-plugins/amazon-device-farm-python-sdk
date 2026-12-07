from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_run_insights import StatusRunInsightsOrStr
from .job_report import JobReport, JobReportDict


class RunInsights(SdkBaseModel):
    status: Optional[StatusRunInsightsOrStr] = UNSET
    """The status of the insights report for the run."""

    job_report: Optional[JobReport] = Field(default=UNSET, alias="jobReport")


class RunInsightsDict(TypedDict):
    status: NotRequired[StatusRunInsightsOrStr]
    job_report: NotRequired[JobReportDict]
