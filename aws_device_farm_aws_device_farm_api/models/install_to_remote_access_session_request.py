from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InstallToRemoteAccessSessionRequest(SdkBaseModel):
    remote_access_session_arn: str = Field(alias="remoteAccessSessionArn")
    """The Amazon Resource Name (ARN) of the remote access session about which you are requesting information."""

    app_arn: str = Field(alias="appArn")
    """The ARN of the app about which you are requesting information."""


class InstallToRemoteAccessSessionRequestDict(TypedDict):
    remote_access_session_arn: str
    app_arn: str
