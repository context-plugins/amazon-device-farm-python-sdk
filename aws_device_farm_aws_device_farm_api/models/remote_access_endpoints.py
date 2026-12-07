from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemoteAccessEndpoints(SdkBaseModel):
    remote_driver_endpoint: Optional[str] = Field(default=UNSET, alias="remoteDriverEndpoint")
    """URL for controlling the device using WebDriver-compliant clients, like Appium, during the remote access
    session."""

    interactive_endpoint: Optional[str] = Field(default=UNSET, alias="interactiveEndpoint")
    """URL for viewing and interacting with the device during the remote access session."""


class RemoteAccessEndpointsDict(TypedDict):
    remote_driver_endpoint: NotRequired[str]
    interactive_endpoint: NotRequired[str]
