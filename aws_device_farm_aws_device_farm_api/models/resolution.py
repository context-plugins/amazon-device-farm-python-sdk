from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Resolution(SdkBaseModel):
    width: Optional[int] = UNSET
    """The screen resolution's width, expressed in pixels."""

    height: Optional[int] = UNSET
    """The screen resolution's height, expressed in pixels."""


class ResolutionDict(TypedDict):
    width: NotRequired[int]
    height: NotRequired[int]
