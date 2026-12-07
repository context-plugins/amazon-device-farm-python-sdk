from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_profile import NetworkProfile, NetworkProfileDict


class ListNetworkProfilesResult(SdkBaseModel):
    network_profiles: Optional[list[NetworkProfile]] = Field(default=UNSET, alias="networkProfiles")
    """A list of the available network profiles."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class ListNetworkProfilesResultDict(TypedDict):
    network_profiles: NotRequired[list[NetworkProfileDict]]
    next_token: NotRequired[str]
