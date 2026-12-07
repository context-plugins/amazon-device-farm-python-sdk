from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRunRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) for the run to delete."""


class DeleteRunRequestDict(TypedDict):
    arn: str
