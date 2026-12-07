from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InsightsType(str, Enum):
    TEST_REPORT = "TEST_REPORT"
    NONE = "NONE"

    __str__ = str.__str__


InsightsTypeOrStr: TypeAlias = Annotated[InsightsType | str, open_enum_validator(InsightsType)]
