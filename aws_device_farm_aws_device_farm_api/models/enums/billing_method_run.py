from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingMethodRun(str, Enum):
    """Specifies the billing method for a test run: metered or unmetered. If the parameter is not specified, the default
    value is metered. If you have unmetered device slots, you must set this to unmetered to use them. Otherwise, the run
    is counted toward metered device minutes."""

    METERED = "METERED"
    UNMETERED = "UNMETERED"

    __str__ = str.__str__


BillingMethodRunOrStr: TypeAlias = Annotated[BillingMethodRun | str, open_enum_validator(BillingMethodRun)]
