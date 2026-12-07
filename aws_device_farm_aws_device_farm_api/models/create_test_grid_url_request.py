from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateTestGridUrlRequest(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    """ARN (from CreateTestGridProject or ListTestGridProjects) to associate with the short-term URL."""

    expires_in_seconds: int = Field(alias="expiresInSeconds")
    """Lifetime, in seconds, of the URL."""


class CreateTestGridUrlRequestDict(TypedDict):
    project_arn: str
    expires_in_seconds: int
