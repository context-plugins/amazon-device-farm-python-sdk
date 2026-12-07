from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remote_access_session import RemoteAccessSession, RemoteAccessSessionDict


class ListRemoteAccessSessionsResult(SdkBaseModel):
    remote_access_sessions: Optional[list[RemoteAccessSession]] = Field(default=UNSET, alias="remoteAccessSessions")
    """A container that represents the metadata from the service about each remote access session you are requesting."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class ListRemoteAccessSessionsResultDict(TypedDict):
    remote_access_sessions: NotRequired[list[RemoteAccessSessionDict]]
    next_token: NotRequired[str]
