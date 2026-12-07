from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .suite import Suite, SuiteDict


class GetSuiteResult(SdkBaseModel):
    suite: Optional[Suite] = UNSET


class GetSuiteResultDict(TypedDict):
    suite: NotRequired[SuiteDict]
