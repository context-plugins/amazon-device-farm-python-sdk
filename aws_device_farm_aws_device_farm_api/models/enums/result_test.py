from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResultTest(str, Enum):
    """The test's result. Allowed values include: PENDING PASSED WARNED FAILED SKIPPED ERRORED STOPPED"""

    PENDING = "PENDING"
    PASSED = "PASSED"
    WARNED = "WARNED"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"
    ERRORED = "ERRORED"
    STOPPED = "STOPPED"

    __str__ = str.__str__


ResultTestOrStr: TypeAlias = Annotated[ResultTest | str, open_enum_validator(ResultTest)]
