from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTest(str, Enum):
    """The test's status. Allowed values include: PENDING PENDING_CONCURRENCY PENDING_DEVICE PROCESSING SCHEDULING
    PREPARING RUNNING COMPLETED STOPPING"""

    PENDING = "PENDING"
    PENDING_CONCURRENCY = "PENDING_CONCURRENCY"
    PENDING_DEVICE = "PENDING_DEVICE"
    PROCESSING = "PROCESSING"
    SCHEDULING = "SCHEDULING"
    PREPARING = "PREPARING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    STOPPING = "STOPPING"

    __str__ = str.__str__


StatusTestOrStr: TypeAlias = Annotated[StatusTest | str, open_enum_validator(StatusTest)]
