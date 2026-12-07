from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .project import Project, ProjectDict


class ListProjectsResult(SdkBaseModel):
    projects: Optional[list[Project]] = UNSET
    """Information about the projects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the number of items that are returned is significantly large, this is an identifier that is also returned. It
    can be used in a subsequent call to this operation to return the next set of items in the list."""


class ListProjectsResultDict(TypedDict):
    projects: NotRequired[list[ProjectDict]]
    next_token: NotRequired[str]
