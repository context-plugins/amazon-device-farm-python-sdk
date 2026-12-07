from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSuiteRequest(SdkBaseModel):
    arn: str
    """The suite's ARN."""


class GetSuiteRequestDict(TypedDict):
    arn: str
