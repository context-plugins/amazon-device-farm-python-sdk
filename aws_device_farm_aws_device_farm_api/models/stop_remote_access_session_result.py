from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remote_access_session import RemoteAccessSession, RemoteAccessSessionDict


class StopRemoteAccessSessionResult(SdkBaseModel):
    remote_access_session: Optional[RemoteAccessSession] = Field(default=UNSET, alias="remoteAccessSession")


class StopRemoteAccessSessionResultDict(TypedDict):
    remote_access_session: NotRequired[RemoteAccessSessionDict]
