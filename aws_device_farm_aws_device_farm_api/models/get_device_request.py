from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDeviceRequest(SdkBaseModel):
    arn: str
    """The device type's ARN."""


class GetDeviceRequestDict(TypedDict):
    arn: str
