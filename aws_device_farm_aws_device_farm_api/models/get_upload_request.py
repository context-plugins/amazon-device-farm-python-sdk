from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetUploadRequest(SdkBaseModel):
    arn: str
    """The upload's ARN."""


class GetUploadRequestDict(TypedDict):
    arn: str
