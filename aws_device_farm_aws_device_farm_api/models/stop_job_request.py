from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopJobRequest(SdkBaseModel):
    arn: str
    """Represents the Amazon Resource Name (ARN) of the Device Farm job to stop."""


class StopJobRequestDict(TypedDict):
    arn: str
