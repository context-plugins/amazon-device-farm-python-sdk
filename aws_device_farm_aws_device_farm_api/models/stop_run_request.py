from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopRunRequest(SdkBaseModel):
    arn: str
    """Represents the Amazon Resource Name (ARN) of the Device Farm run to stop."""


class StopRunRequestDict(TypedDict):
    arn: str
