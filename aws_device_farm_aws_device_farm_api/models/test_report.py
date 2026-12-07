from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_report_metrics import TestReportMetrics, TestReportMetricsDict


class TestReport(SdkBaseModel):
    message: Optional[str] = UNSET
    """A message associated with the test report."""

    metrics: Optional[TestReportMetrics] = UNSET
    test_details_url: Optional[str] = Field(default=UNSET, alias="testDetailsUrl")
    """A URL to the detailed test results."""


class TestReportDict(TypedDict):
    message: NotRequired[str]
    metrics: NotRequired[TestReportMetricsDict]
    test_details_url: NotRequired[str]
