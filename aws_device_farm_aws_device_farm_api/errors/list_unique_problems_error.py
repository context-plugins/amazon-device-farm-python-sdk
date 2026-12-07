from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListUniqueProblemsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListUniqueProblemsError:
    def map(self, status_code: int, content: bytes) -> ListUniqueProblemsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_unique_problems_error_mapper: Final[ErrorMapper[ListUniqueProblemsErrorBody]] = _ListUniqueProblemsError()
