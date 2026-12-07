from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResultCode(str, Enum):
    """Supporting field for the result field. Set only if result is SKIPPED. PARSING_FAILED if the result is skipped
    because of test package parsing failure."""

    PARSING_FAILED = "PARSING_FAILED"
    VPC_ENDPOINT_SETUP_FAILED = "VPC_ENDPOINT_SETUP_FAILED"

    __str__ = str.__str__


ResultCodeOrStr: TypeAlias = Annotated[ResultCode | str, open_enum_validator(ResultCode)]
