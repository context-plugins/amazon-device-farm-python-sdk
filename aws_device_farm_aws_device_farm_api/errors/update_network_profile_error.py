from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateNetworkProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateNetworkProfileError:
    def map(self, status_code: int, content: bytes) -> UpdateNetworkProfileErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_network_profile_error_mapper: Final[ErrorMapper[UpdateNetworkProfileErrorBody]] = _UpdateNetworkProfileError()
