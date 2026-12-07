from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRunErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRunError:
    def map(self, status_code: int, content: bytes) -> GetRunErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_run_error_mapper: Final[ErrorMapper[GetRunErrorBody]] = _GetRunError()
