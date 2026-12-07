from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpload(str, Enum):
    """The upload's status. Must be one of the following values: FAILED INITIALIZED PROCESSING SUCCEEDED"""

    INITIALIZED = "INITIALIZED"
    PROCESSING = "PROCESSING"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusUploadOrStr: TypeAlias = Annotated[StatusUpload | str, open_enum_validator(StatusUpload)]
