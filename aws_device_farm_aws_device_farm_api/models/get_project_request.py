from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetProjectRequest(SdkBaseModel):
    arn: str
    """The project's ARN."""


class GetProjectRequestDict(TypedDict):
    arn: str
