from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job import Job, JobDict


class GetJobResult(SdkBaseModel):
    job: Optional[Job] = UNSET


class GetJobResultDict(TypedDict):
    job: NotRequired[JobDict]
