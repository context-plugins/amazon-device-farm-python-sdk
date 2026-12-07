from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateTestGridProjectErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateTestGridProjectError:
    def map(self, status_code: int, content: bytes) -> CreateTestGridProjectErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_test_grid_project_error_mapper: Final[
    ErrorMapper[CreateTestGridProjectErrorBody]
] = _CreateTestGridProjectError()
