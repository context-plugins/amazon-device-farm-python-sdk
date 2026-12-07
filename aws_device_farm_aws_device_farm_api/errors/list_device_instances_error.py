from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDeviceInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDeviceInstancesError:
    def map(self, status_code: int, content: bytes) -> ListDeviceInstancesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_device_instances_error_mapper: Final[ErrorMapper[ListDeviceInstancesErrorBody]] = _ListDeviceInstancesError()
