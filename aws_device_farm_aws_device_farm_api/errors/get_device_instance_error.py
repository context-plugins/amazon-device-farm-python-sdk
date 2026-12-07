from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDeviceInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDeviceInstanceError:
    def map(self, status_code: int, content: bytes) -> GetDeviceInstanceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_device_instance_error_mapper: Final[ErrorMapper[GetDeviceInstanceErrorBody]] = _GetDeviceInstanceError()
