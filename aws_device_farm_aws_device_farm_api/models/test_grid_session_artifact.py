from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_test_grid_session_artifact import TypeTestGridSessionArtifactOrStr


class TestGridSessionArtifact(SdkBaseModel):
    filename: Optional[str] = UNSET
    """The file name of the artifact."""

    type_: Optional[TypeTestGridSessionArtifactOrStr] = Field(default=UNSET, alias="type")
    """The kind of artifact."""

    url: Optional[str] = UNSET
    """A semi-stable URL to the content of the object."""


class TestGridSessionArtifactDict(TypedDict):
    filename: NotRequired[str]
    type_: NotRequired[TypeTestGridSessionArtifactOrStr]
    url: NotRequired[str]
