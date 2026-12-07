from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDeviceInstanceRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the instance you're requesting information about."""


class GetDeviceInstanceRequestDict(TypedDict):
    arn: str
