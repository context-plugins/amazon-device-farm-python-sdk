from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateTestGridUrlErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateTestGridUrlError:
    def map(self, status_code: int, content: bytes) -> CreateTestGridUrlErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_test_grid_url_error_mapper: Final[ErrorMapper[CreateTestGridUrlErrorBody]] = _CreateTestGridUrlError()
