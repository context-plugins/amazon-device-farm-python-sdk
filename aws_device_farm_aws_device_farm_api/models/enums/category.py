from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Category(str, Enum):
    """The upload's category. Allowed values include: CURATED: An upload managed by AWS Device Farm. PRIVATE: An upload
    managed by the AWS Device Farm customer."""

    CURATED = "CURATED"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


CategoryOrStr: TypeAlias = Annotated[Category | str, open_enum_validator(Category)]
