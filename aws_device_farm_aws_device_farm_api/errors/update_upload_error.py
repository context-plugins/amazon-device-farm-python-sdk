from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateUploadErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateUploadError:
    def map(self, status_code: int, content: bytes) -> UpdateUploadErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_upload_error_mapper: Final[ErrorMapper[UpdateUploadErrorBody]] = _UpdateUploadError()
