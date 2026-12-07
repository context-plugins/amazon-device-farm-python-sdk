from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ScheduleRunErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ScheduleRunError:
    def map(self, status_code: int, content: bytes) -> ScheduleRunErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


schedule_run_error_mapper: Final[ErrorMapper[ScheduleRunErrorBody]] = _ScheduleRunError()
