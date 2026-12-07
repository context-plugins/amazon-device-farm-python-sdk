from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListNetworkProfilesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListNetworkProfilesError:
    def map(self, status_code: int, content: bytes) -> ListNetworkProfilesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_network_profiles_error_mapper: Final[ErrorMapper[ListNetworkProfilesErrorBody]] = _ListNetworkProfilesError()
