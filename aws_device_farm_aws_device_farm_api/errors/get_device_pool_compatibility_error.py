from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDevicePoolCompatibilityErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDevicePoolCompatibilityError:
    def map(self, status_code: int, content: bytes) -> GetDevicePoolCompatibilityErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_device_pool_compatibility_error_mapper: Final[
    ErrorMapper[GetDevicePoolCompatibilityErrorBody]
] = _GetDevicePoolCompatibilityError()
