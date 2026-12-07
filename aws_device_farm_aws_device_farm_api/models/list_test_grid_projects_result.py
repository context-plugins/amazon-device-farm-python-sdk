from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_grid_project import TestGridProject, TestGridProjectDict


class ListTestGridProjectsResult(SdkBaseModel):
    test_grid_projects: Optional[list[TestGridProject]] = Field(default=UNSET, alias="testGridProjects")
    """The list of TestGridProjects, based on a ListTestGridProjectsRequest."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Used for pagination. Pass into ListTestGridProjects to get more results in a paginated request."""


class ListTestGridProjectsResultDict(TypedDict):
    test_grid_projects: NotRequired[list[TestGridProjectDict]]
    next_token: NotRequired[str]
