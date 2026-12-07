from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetInstanceProfileRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of an instance profile."""


class GetInstanceProfileRequestDict(TypedDict):
    arn: str
