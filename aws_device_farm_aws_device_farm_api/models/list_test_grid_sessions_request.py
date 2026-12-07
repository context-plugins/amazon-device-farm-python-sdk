from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_list_test_grid_sessions_request import StatusListTestGridSessionsRequestOrStr


class ListTestGridSessionsRequest(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    """ARN of a TestGridProject."""

    status: Optional[StatusListTestGridSessionsRequestOrStr] = UNSET
    """Return only sessions in this state."""

    creation_time_after: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTimeAfter")
    """Return only sessions created after this time."""

    creation_time_before: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTimeBefore")
    """Return only sessions created before this time."""

    end_time_after: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTimeAfter")
    """Return only sessions that ended after this time."""

    end_time_before: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTimeBefore")
    """Return only sessions that ended before this time."""

    max_result: Optional[int] = Field(default=UNSET, alias="maxResult")
    """Return only this many results at a time."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token."""


class ListTestGridSessionsRequestDict(TypedDict):
    project_arn: str
    status: NotRequired[StatusListTestGridSessionsRequestOrStr]
    creation_time_after: NotRequired[RFC3339DateTime]
    creation_time_before: NotRequired[RFC3339DateTime]
    end_time_after: NotRequired[RFC3339DateTime]
    end_time_before: NotRequired[RFC3339DateTime]
    max_result: NotRequired[int]
    next_token: NotRequired[str]
