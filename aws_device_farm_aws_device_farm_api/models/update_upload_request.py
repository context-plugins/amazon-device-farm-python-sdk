from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateUploadRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the uploaded test spec."""

    name: Optional[str] = UNSET
    """The upload's test spec file name. The name must not contain any forward slashes (/). The test spec file name must
    end with the .yaml or .yml file extension."""

    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    """The upload's content type (for example, application/x-yaml)."""

    edit_content: Optional[bool] = Field(default=UNSET, alias="editContent")
    """Set to true if the YAML file has changed and must be updated. Otherwise, set to false."""


class UpdateUploadRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    content_type: NotRequired[str]
    edit_content: NotRequired[bool]
