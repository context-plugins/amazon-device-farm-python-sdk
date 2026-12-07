from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetUploadErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetUploadError:
    def map(self, status_code: int, content: bytes) -> GetUploadErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_upload_error_mapper: Final[ErrorMapper[GetUploadErrorBody]] = _GetUploadError()
