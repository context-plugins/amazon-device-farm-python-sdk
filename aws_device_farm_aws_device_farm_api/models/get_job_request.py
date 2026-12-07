from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetJobRequest(SdkBaseModel):
    arn: str
    """The job's ARN."""


class GetJobRequestDict(TypedDict):
    arn: str
