from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRunRequest(SdkBaseModel):
    arn: str
    """The run's ARN."""


class GetRunRequestDict(TypedDict):
    arn: str
