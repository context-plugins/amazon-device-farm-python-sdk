from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteUploadRequest(SdkBaseModel):
    arn: str
    """Represents the Amazon Resource Name (ARN) of the Device Farm upload to delete."""


class DeleteUploadRequestDict(TypedDict):
    arn: str
