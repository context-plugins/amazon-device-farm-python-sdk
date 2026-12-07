from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSuite(str, Enum):
    """The suite's status. Allowed values include: PENDING PENDING_CONCURRENCY PENDING_DEVICE PROCESSING SCHEDULING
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


StatusSuiteOrStr: TypeAlias = Annotated[StatusSuite | str, open_enum_validator(StatusSuite)]
