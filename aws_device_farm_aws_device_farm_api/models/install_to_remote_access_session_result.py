from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .upload import Upload, UploadDict


class InstallToRemoteAccessSessionResult(SdkBaseModel):
    app_upload: Optional[Upload] = Field(default=UNSET, alias="appUpload")


class InstallToRemoteAccessSessionResultDict(TypedDict):
    app_upload: NotRequired[UploadDict]
