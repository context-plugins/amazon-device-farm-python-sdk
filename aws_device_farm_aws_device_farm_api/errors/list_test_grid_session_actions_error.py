from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTestGridSessionActionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTestGridSessionActionsError:
    def map(self, status_code: int, content: bytes) -> ListTestGridSessionActionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_test_grid_session_actions_error_mapper: Final[
    ErrorMapper[ListTestGridSessionActionsErrorBody]
] = _ListTestGridSessionActionsError()
