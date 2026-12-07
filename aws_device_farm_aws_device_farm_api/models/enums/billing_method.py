from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingMethod(str, Enum):
    """The billing method for the remote access session."""

    METERED = "METERED"
    UNMETERED = "UNMETERED"

    __str__ = str.__str__


BillingMethodOrStr: TypeAlias = Annotated[BillingMethod | str, open_enum_validator(BillingMethod)]
