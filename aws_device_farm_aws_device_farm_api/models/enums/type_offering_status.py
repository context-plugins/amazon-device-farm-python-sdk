from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeOfferingStatus(str, Enum):
    """The type specified for the offering status."""

    PURCHASE = "PURCHASE"
    RENEW = "RENEW"
    SYSTEM = "SYSTEM"

    __str__ = str.__str__


TypeOfferingStatusOrStr: TypeAlias = Annotated[TypeOfferingStatus | str, open_enum_validator(TypeOfferingStatus)]
