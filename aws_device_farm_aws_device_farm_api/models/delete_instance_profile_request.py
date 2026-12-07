from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteInstanceProfileRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the instance profile you are requesting to delete."""


class DeleteInstanceProfileRequestDict(TypedDict):
    arn: str
