from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeviceProxy(SdkBaseModel):
    host: str
    """Hostname or IPv4 address of the proxy."""

    port: int
    """The port number on which the http/s proxy is listening."""


class DeviceProxyDict(TypedDict):
    host: str
    port: int
