from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetTestGridSessionRequest(SdkBaseModel):
    project_arn: Optional[str] = Field(default=UNSET, alias="projectArn")
    """The ARN for the project that this session belongs to. See CreateTestGridProject and ListTestGridProjects."""

    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """An ID associated with this session."""

    session_arn: Optional[str] = Field(default=UNSET, alias="sessionArn")
    """An ARN that uniquely identifies a TestGridSession."""


class GetTestGridSessionRequestDict(TypedDict):
    project_arn: NotRequired[str]
    session_id: NotRequired[str]
    session_arn: NotRequired[str]
