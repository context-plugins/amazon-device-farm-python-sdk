from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTestsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTestsError:
    def map(self, status_code: int, content: bytes) -> ListTestsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_tests_error_mapper: Final[ErrorMapper[ListTestsErrorBody]] = _ListTestsError()
