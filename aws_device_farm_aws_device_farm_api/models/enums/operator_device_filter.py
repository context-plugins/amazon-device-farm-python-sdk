from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatorDeviceFilter(str, Enum):
    """Specifies how Device Farm compares the filter's attribute to the value. See the attribute descriptions."""

    EQUALS = "EQUALS"
    LESS_THAN = "LESS_THAN"
    LESS_THAN_OR_EQUALS = "LESS_THAN_OR_EQUALS"
    GREATER_THAN = "GREATER_THAN"
    GREATER_THAN_OR_EQUALS = "GREATER_THAN_OR_EQUALS"
    IN = "IN"
    NOT_IN = "NOT_IN"
    CONTAINS = "CONTAINS"

    __str__ = str.__str__


OperatorDeviceFilterOrStr: TypeAlias = Annotated[OperatorDeviceFilter | str, open_enum_validator(OperatorDeviceFilter)]
