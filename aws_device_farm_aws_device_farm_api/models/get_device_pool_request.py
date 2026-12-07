from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDevicePoolRequest(SdkBaseModel):
    arn: str
    """The device pool's ARN."""


class GetDevicePoolRequestDict(TypedDict):
    arn: str
