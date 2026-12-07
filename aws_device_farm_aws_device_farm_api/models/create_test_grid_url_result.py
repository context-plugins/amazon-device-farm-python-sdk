from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateTestGridUrlResult(SdkBaseModel):
    url: Optional[str] = UNSET
    """A signed URL, expiring in the time specified by the CreateTestGridUrlRequest, to be passed to a
    RemoteWebDriver."""

    expires: Optional[RFC3339DateTime] = UNSET
    """The number of seconds the URL stays active from creation."""


class CreateTestGridUrlResultDict(TypedDict):
    url: NotRequired[str]
    expires: NotRequired[RFC3339DateTime]
