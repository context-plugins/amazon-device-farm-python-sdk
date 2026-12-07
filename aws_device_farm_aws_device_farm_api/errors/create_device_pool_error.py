from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDevicePoolErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDevicePoolError:
    def map(self, status_code: int, content: bytes) -> CreateDevicePoolErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_device_pool_error_mapper: Final[ErrorMapper[CreateDevicePoolErrorBody]] = _CreateDevicePoolError()
