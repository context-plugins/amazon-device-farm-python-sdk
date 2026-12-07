from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_settings import AccountSettings, AccountSettingsDict


class GetAccountSettingsResult(SdkBaseModel):
    account_settings: Optional[AccountSettings] = Field(default=UNSET, alias="accountSettings")


class GetAccountSettingsResultDict(TypedDict):
    account_settings: NotRequired[AccountSettingsDict]
