from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListProjectsRequest(SdkBaseModel):
    arn: Optional[str] = UNSET
    """Optional. If no Amazon Resource Name (ARN) is specified, then AWS Device Farm returns a list of all projects for
    the AWS account. You can also specify a project ARN."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class ListProjectsRequestDict(TypedDict):
    arn: NotRequired[str]
    next_token: NotRequired[str]
