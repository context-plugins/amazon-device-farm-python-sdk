from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateNetworkProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateNetworkProfileError:
    def map(self, status_code: int, content: bytes) -> CreateNetworkProfileErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_network_profile_error_mapper: Final[ErrorMapper[CreateNetworkProfileErrorBody]] = _CreateNetworkProfileError()
