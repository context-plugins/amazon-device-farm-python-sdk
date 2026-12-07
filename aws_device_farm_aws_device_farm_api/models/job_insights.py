from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_job_insights import StatusJobInsightsOrStr
from .test_report import TestReport, TestReportDict


class JobInsights(SdkBaseModel):
    status: Optional[StatusJobInsightsOrStr] = UNSET
    """The status of the insights report for the job."""

    test_report: Optional[TestReport] = Field(default=UNSET, alias="testReport")


class JobInsightsDict(TypedDict):
    status: NotRequired[StatusJobInsightsOrStr]
    test_report: NotRequired[TestReportDict]
