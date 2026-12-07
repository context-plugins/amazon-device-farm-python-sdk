from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopRemoteAccessSessionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopRemoteAccessSessionError:
    def map(self, status_code: int, content: bytes) -> StopRemoteAccessSessionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_remote_access_session_error_mapper: Final[
    ErrorMapper[StopRemoteAccessSessionErrorBody]
] = _StopRemoteAccessSessionError()
