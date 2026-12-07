from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateTestGridProjectErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateTestGridProjectError:
    def map(self, status_code: int, content: bytes) -> UpdateTestGridProjectErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_test_grid_project_error_mapper: Final[
    ErrorMapper[UpdateTestGridProjectErrorBody]
] = _UpdateTestGridProjectError()
