from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetNetworkProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetNetworkProfileError:
    def map(self, status_code: int, content: bytes) -> GetNetworkProfileErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_network_profile_error_mapper: Final[ErrorMapper[GetNetworkProfileErrorBody]] = _GetNetworkProfileError()
