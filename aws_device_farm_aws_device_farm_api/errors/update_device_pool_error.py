from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDevicePoolErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDevicePoolError:
    def map(self, status_code: int, content: bytes) -> UpdateDevicePoolErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_device_pool_error_mapper: Final[ErrorMapper[UpdateDevicePoolErrorBody]] = _UpdateDevicePoolError()
