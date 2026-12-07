from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ArgumentExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Any additional information about the exception."""


class ArgumentExceptionErrorDict(TypedDict):
    message: NotRequired[str]
