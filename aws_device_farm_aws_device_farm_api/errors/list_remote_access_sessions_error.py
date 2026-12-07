from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRemoteAccessSessionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRemoteAccessSessionsError:
    def map(self, status_code: int, content: bytes) -> ListRemoteAccessSessionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_remote_access_sessions_error_mapper: Final[
    ErrorMapper[ListRemoteAccessSessionsErrorBody]
] = _ListRemoteAccessSessionsError()
