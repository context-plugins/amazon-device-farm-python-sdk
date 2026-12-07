from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListArtifactsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListArtifactsError:
    def map(self, status_code: int, content: bytes) -> ListArtifactsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_artifacts_error_mapper: Final[ErrorMapper[ListArtifactsErrorBody]] = _ListArtifactsError()
