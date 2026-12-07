from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRemoteAccessSessionRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the session for which you want to delete remote access."""


class DeleteRemoteAccessSessionRequestDict(TypedDict):
    arn: str
