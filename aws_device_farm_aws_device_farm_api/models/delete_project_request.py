from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteProjectRequest(SdkBaseModel):
    arn: str
    """Represents the Amazon Resource Name (ARN) of the Device Farm project to delete."""


class DeleteProjectRequestDict(TypedDict):
    arn: str
