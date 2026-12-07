from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteUploadErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteUploadError:
    def map(self, status_code: int, content: bytes) -> DeleteUploadErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_upload_error_mapper: Final[ErrorMapper[DeleteUploadErrorBody]] = _DeleteUploadError()
