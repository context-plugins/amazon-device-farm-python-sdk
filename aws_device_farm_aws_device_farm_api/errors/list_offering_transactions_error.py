from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListOfferingTransactionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListOfferingTransactionsError:
    def map(self, status_code: int, content: bytes) -> ListOfferingTransactionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_offering_transactions_error_mapper: Final[
    ErrorMapper[ListOfferingTransactionsErrorBody]
] = _ListOfferingTransactionsError()
