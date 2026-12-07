from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTestGridProjectRequest(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    """The ARN of the project to delete, from CreateTestGridProject or ListTestGridProjects."""


class DeleteTestGridProjectRequestDict(TypedDict):
    project_arn: str
