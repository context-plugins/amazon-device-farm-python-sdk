from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDevicePoolRequest(SdkBaseModel):
    arn: str
    """Represents the Amazon Resource Name (ARN) of the Device Farm device pool to delete."""


class DeleteDevicePoolRequestDict(TypedDict):
    arn: str
