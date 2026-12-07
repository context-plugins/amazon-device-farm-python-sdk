from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingMethodRemoteAccessSession(str, Enum):
    """The billing method of the remote access session. Possible values include METERED or UNMETERED. For more
    information about metered devices, see AWS Device Farm terminology."""

    METERED = "METERED"
    UNMETERED = "UNMETERED"

    __str__ = str.__str__


BillingMethodRemoteAccessSessionOrStr: TypeAlias = Annotated[
    BillingMethodRemoteAccessSession | str, open_enum_validator(BillingMethodRemoteAccessSession)
]
