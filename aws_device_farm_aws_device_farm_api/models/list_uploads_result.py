from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .upload import Upload, UploadDict


class ListUploadsResult(SdkBaseModel):
    uploads: Optional[list[Upload]] = UNSET
    """Information about the uploads."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the number of items that are returned is significantly large, this is an identifier that is also returned. It
    can be used in a subsequent call to this operation to return the next set of items in the list."""


class ListUploadsResultDict(TypedDict):
    uploads: NotRequired[list[UploadDict]]
    next_token: NotRequired[str]
