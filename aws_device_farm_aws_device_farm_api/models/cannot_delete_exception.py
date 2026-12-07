from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CannotDeleteException(SdkBaseModel):
    message: Optional[str] = UNSET


class CannotDeleteExceptionDict(TypedDict):
    message: NotRequired[str]
