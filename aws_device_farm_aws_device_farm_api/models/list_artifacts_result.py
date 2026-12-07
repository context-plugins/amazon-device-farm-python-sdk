from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .artifact import Artifact, ArtifactDict


class ListArtifactsResult(SdkBaseModel):
    artifacts: Optional[list[Artifact]] = UNSET
    """Information about the artifacts."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the number of items that are returned is significantly large, this is an identifier that is also returned. It
    can be used in a subsequent call to this operation to return the next set of items in the list."""


class ListArtifactsResultDict(TypedDict):
    artifacts: NotRequired[list[ArtifactDict]]
    next_token: NotRequired[str]
