from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetVpceConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetVpceConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetVpceConfigurationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_vpce_configuration_error_mapper: Final[ErrorMapper[GetVpceConfigurationErrorBody]] = _GetVpceConfigurationError()
