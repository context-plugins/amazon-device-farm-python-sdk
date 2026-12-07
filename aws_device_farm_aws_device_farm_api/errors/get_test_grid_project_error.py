from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTestGridProjectErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTestGridProjectError:
    def map(self, status_code: int, content: bytes) -> GetTestGridProjectErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_test_grid_project_error_mapper: Final[ErrorMapper[GetTestGridProjectErrorBody]] = _GetTestGridProjectError()
