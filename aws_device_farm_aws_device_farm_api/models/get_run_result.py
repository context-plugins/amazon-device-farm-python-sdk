from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .run import Run, RunDict


class GetRunResult(SdkBaseModel):
    run: Optional[Run] = UNSET


class GetRunResultDict(TypedDict):
    run: NotRequired[RunDict]
