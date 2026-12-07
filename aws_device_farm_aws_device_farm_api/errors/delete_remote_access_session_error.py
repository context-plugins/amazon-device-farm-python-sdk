from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteRemoteAccessSessionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteRemoteAccessSessionError:
    def map(self, status_code: int, content: bytes) -> DeleteRemoteAccessSessionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_remote_access_session_error_mapper: Final[
    ErrorMapper[DeleteRemoteAccessSessionErrorBody]
] = _DeleteRemoteAccessSessionError()
