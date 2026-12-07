from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteRunErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteRunError:
    def map(self, status_code: int, content: bytes) -> DeleteRunErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_run_error_mapper: Final[ErrorMapper[DeleteRunErrorBody]] = _DeleteRunError()
