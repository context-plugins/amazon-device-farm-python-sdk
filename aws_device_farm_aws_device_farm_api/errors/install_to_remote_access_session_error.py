from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

InstallToRemoteAccessSessionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _InstallToRemoteAccessSessionError:
    def map(self, status_code: int, content: bytes) -> InstallToRemoteAccessSessionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


install_to_remote_access_session_error_mapper: Final[
    ErrorMapper[InstallToRemoteAccessSessionErrorBody]
] = _InstallToRemoteAccessSessionError()
