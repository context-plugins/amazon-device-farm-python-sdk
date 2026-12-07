from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetTestRequest(SdkBaseModel):
    arn: str
    """The test's ARN."""


class GetTestRequestDict(TypedDict):
    arn: str
