from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateVpceConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateVpceConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdateVpceConfigurationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_vpce_configuration_error_mapper: Final[
    ErrorMapper[UpdateVpceConfigurationErrorBody]
] = _UpdateVpceConfigurationError()
