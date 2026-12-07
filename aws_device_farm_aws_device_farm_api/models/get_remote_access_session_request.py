from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRemoteAccessSessionRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the remote access session about which you want to get session information."""


class GetRemoteAccessSessionRequestDict(TypedDict):
    arn: str
