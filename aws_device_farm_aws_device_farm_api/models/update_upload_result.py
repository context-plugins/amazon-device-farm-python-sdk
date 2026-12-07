from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .upload import Upload, UploadDict


class UpdateUploadResult(SdkBaseModel):
    upload: Optional[Upload] = UNSET


class UpdateUploadResultDict(TypedDict):
    upload: NotRequired[UploadDict]
