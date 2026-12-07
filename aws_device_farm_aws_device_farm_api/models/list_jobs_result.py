from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job import Job, JobDict


class ListJobsResult(SdkBaseModel):
    jobs: Optional[list[Job]] = UNSET
    """Information about the jobs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the number of items that are returned is significantly large, this is an identifier that is also returned. It
    can be used in a subsequent call to this operation to return the next set of items in the list."""


class ListJobsResultDict(TypedDict):
    jobs: NotRequired[list[JobDict]]
    next_token: NotRequired[str]
