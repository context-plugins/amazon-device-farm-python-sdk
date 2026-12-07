from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormFactor(str, Enum):
    """The device's form factor. Allowed values include: PHONE TABLET"""

    PHONE = "PHONE"
    TABLET = "TABLET"

    __str__ = str.__str__


FormFactorOrStr: TypeAlias = Annotated[FormFactor | str, open_enum_validator(FormFactor)]
