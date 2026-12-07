from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .run import Run, RunDict


class StopRunResult(SdkBaseModel):
    run: Optional[Run] = UNSET


class StopRunResultDict(TypedDict):
    run: NotRequired[RunDict]
