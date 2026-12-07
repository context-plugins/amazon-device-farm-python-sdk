from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateUploadErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateUploadError:
    def map(self, status_code: int, content: bytes) -> CreateUploadErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_upload_error_mapper: Final[ErrorMapper[CreateUploadErrorBody]] = _CreateUploadError()
