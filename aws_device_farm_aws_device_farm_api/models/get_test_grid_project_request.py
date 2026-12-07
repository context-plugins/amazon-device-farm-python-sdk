from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetTestGridProjectRequest(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    """The ARN of the Selenium testing project, from either CreateTestGridProject or ListTestGridProjects."""


class GetTestGridProjectRequestDict(TypedDict):
    project_arn: str
