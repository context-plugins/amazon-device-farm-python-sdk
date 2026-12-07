from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListOfferingPromotionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListOfferingPromotionsError:
    def map(self, status_code: int, content: bytes) -> ListOfferingPromotionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_offering_promotions_error_mapper: Final[
    ErrorMapper[ListOfferingPromotionsErrorBody]
] = _ListOfferingPromotionsError()
