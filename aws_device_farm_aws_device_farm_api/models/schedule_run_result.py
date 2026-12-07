from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .run import Run, RunDict


class ScheduleRunResult(SdkBaseModel):
    run: Optional[Run] = UNSET


class ScheduleRunResultDict(TypedDict):
    run: NotRequired[RunDict]
