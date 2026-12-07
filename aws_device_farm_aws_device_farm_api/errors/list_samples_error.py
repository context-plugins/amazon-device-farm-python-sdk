from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSamplesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSamplesError:
    def map(self, status_code: int, content: bytes) -> ListSamplesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_samples_error_mapper: Final[ErrorMapper[ListSamplesErrorBody]] = _ListSamplesError()
