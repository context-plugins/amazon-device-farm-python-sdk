from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopRunErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopRunError:
    def map(self, status_code: int, content: bytes) -> StopRunErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_run_error_mapper: Final[ErrorMapper[StopRunErrorBody]] = _StopRunError()
