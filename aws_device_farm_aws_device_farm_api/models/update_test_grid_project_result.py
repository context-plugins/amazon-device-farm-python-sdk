from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_grid_project import TestGridProject, TestGridProjectDict


class UpdateTestGridProjectResult(SdkBaseModel):
    test_grid_project: Optional[TestGridProject] = Field(default=UNSET, alias="testGridProject")


class UpdateTestGridProjectResultDict(TypedDict):
    test_grid_project: NotRequired[TestGridProjectDict]
