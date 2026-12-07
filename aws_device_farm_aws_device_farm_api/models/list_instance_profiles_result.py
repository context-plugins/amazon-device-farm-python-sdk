from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_profile import InstanceProfile, InstanceProfileDict


class ListInstanceProfilesResult(SdkBaseModel):
    instance_profiles: Optional[list[InstanceProfile]] = Field(default=UNSET, alias="instanceProfiles")
    """An object that contains information about your instance profiles."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that can be used in the next call to this operation to return the next set of items in the list."""


class ListInstanceProfilesResultDict(TypedDict):
    instance_profiles: NotRequired[list[InstanceProfileDict]]
    next_token: NotRequired[str]
