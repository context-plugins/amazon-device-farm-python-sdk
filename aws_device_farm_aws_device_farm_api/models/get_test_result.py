from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test import Test, TestDict


class GetTestResult(SdkBaseModel):
    test: Optional[Test] = UNSET


class GetTestResultDict(TypedDict):
    test: NotRequired[TestDict]
