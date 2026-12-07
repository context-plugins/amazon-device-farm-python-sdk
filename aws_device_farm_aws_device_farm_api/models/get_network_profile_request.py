from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetNetworkProfileRequest(SdkBaseModel):
    arn: str
    """The ARN of the network profile to return information about."""


class GetNetworkProfileRequestDict(TypedDict):
    arn: str
