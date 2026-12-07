from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDeviceInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDeviceInstanceError:
    def map(self, status_code: int, content: bytes) -> UpdateDeviceInstanceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_device_instance_error_mapper: Final[ErrorMapper[UpdateDeviceInstanceErrorBody]] = _UpdateDeviceInstanceError()
