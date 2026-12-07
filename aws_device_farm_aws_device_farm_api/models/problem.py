from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device import Device, DeviceDict
from .enums.result_problem import ResultProblemOrStr
from .problem_detail import ProblemDetail, ProblemDetailDict


class Problem(SdkBaseModel):
    run: Optional[ProblemDetail] = UNSET
    job: Optional[ProblemDetail] = UNSET
    suite: Optional[ProblemDetail] = UNSET
    test: Optional[ProblemDetail] = UNSET
    device: Optional[Device] = UNSET
    result: Optional[ResultProblemOrStr] = UNSET
    """The problem's result. Allowed values include: PENDING PASSED WARNED FAILED SKIPPED ERRORED STOPPED"""

    message: Optional[str] = UNSET
    """A message about the problem's result."""


class ProblemDict(TypedDict):
    run: NotRequired[ProblemDetailDict]
    job: NotRequired[ProblemDetailDict]
    suite: NotRequired[ProblemDetailDict]
    test: NotRequired[ProblemDetailDict]
    device: NotRequired[DeviceDict]
    result: NotRequired[ResultProblemOrStr]
    message: NotRequired[str]
