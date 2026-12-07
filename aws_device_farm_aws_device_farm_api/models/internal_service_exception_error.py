from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServiceExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InternalServiceExceptionErrorDict(TypedDict):
    message: NotRequired[str]
