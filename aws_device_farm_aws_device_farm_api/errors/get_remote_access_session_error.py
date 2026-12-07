from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRemoteAccessSessionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRemoteAccessSessionError:
    def map(self, status_code: int, content: bytes) -> GetRemoteAccessSessionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_remote_access_session_error_mapper: Final[
    ErrorMapper[GetRemoteAccessSessionErrorBody]
] = _GetRemoteAccessSessionError()
