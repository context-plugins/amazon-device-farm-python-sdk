from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServiceException(SdkBaseModel):
    message: Optional[str] = UNSET


class InternalServiceExceptionDict(TypedDict):
    message: NotRequired[str]
