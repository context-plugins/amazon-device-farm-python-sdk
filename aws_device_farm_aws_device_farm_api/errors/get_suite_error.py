from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSuiteErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSuiteError:
    def map(self, status_code: int, content: bytes) -> GetSuiteErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_suite_error_mapper: Final[ErrorMapper[GetSuiteErrorBody]] = _GetSuiteError()
