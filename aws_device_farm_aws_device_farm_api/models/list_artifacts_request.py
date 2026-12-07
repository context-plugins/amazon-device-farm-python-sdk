from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_list_artifacts_request import TypeListArtifactsRequestOrStr


class ListArtifactsRequest(SdkBaseModel):
    arn: str
    """The run, job, suite, or test ARN."""

    type_: TypeListArtifactsRequestOrStr = Field(alias="type")
    """The artifacts' type. Allowed values include: FILE LOG SCREENSHOT"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class ListArtifactsRequestDict(TypedDict):
    arn: str
    type_: TypeListArtifactsRequestOrStr
    next_token: NotRequired[str]
