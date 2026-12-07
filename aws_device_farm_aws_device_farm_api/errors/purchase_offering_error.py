from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PurchaseOfferingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PurchaseOfferingError:
    def map(self, status_code: int, content: bytes) -> PurchaseOfferingErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


purchase_offering_error_mapper: Final[ErrorMapper[PurchaseOfferingErrorBody]] = _PurchaseOfferingError()
