from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .problem import Problem, ProblemDict


class UniqueProblem(SdkBaseModel):
    message: Optional[str] = UNSET
    """A message about the unique problems' result."""

    problems: Optional[list[Problem]] = UNSET
    """Information about the problems."""


class UniqueProblemDict(TypedDict):
    message: NotRequired[str]
    problems: NotRequired[list[ProblemDict]]
