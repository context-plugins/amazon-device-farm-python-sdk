from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteNetworkProfileRequest(SdkBaseModel):
    arn: str
    """The ARN of the network profile to delete."""


class DeleteNetworkProfileRequestDict(TypedDict):
    arn: str
