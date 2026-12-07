from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDevicePoolErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDevicePoolError:
    def map(self, status_code: int, content: bytes) -> DeleteDevicePoolErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_device_pool_error_mapper: Final[ErrorMapper[DeleteDevicePoolErrorBody]] = _DeleteDevicePoolError()
