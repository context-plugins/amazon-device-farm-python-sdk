from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteTestGridProjectErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteTestGridProjectError:
    def map(self, status_code: int, content: bytes) -> DeleteTestGridProjectErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_test_grid_project_error_mapper: Final[
    ErrorMapper[DeleteTestGridProjectErrorBody]
] = _DeleteTestGridProjectError()
