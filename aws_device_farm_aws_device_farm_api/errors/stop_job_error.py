from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopJobError:
    def map(self, status_code: int, content: bytes) -> StopJobErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_job_error_mapper: Final[ErrorMapper[StopJobErrorBody]] = _StopJobError()
