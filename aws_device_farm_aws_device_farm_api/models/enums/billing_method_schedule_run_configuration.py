from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingMethodScheduleRunConfiguration(str, Enum):
    """Specifies the billing method for a test run: metered or unmetered. If the parameter is not specified, the default
    value is metered. If you have purchased unmetered device slots, you must set this parameter to unmetered to make use
    of them. Otherwise, your run counts against your metered time."""

    METERED = "METERED"
    UNMETERED = "UNMETERED"

    __str__ = str.__str__


BillingMethodScheduleRunConfigurationOrStr: TypeAlias = Annotated[
    BillingMethodScheduleRunConfiguration | str, open_enum_validator(BillingMethodScheduleRunConfiguration)
]
