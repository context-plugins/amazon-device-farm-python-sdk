from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListOfferingTransactions(str, Enum):
    DEVICE_FARM_20150623_LIST_OFFERING_TRANSACTIONS = "DeviceFarm_20150623.ListOfferingTransactions"

    __str__ = str.__str__


XAmzTargetListOfferingTransactionsOrStr: TypeAlias = Annotated[
    XAmzTargetListOfferingTransactions | str, open_enum_validator(XAmzTargetListOfferingTransactions)
]
