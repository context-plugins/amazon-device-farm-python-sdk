from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteVpceConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteVpceConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteVpceConfigurationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_vpce_configuration_error_mapper: Final[
    ErrorMapper[DeleteVpceConfigurationErrorBody]
] = _DeleteVpceConfigurationError()
