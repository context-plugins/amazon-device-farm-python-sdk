from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProblemDetail(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The problem detail's ARN."""

    name: Optional[str] = UNSET
    """The problem detail's name."""


class ProblemDetailDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
