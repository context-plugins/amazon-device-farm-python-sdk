from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_profile import NetworkProfile, NetworkProfileDict


class UpdateNetworkProfileResult(SdkBaseModel):
    network_profile: Optional[NetworkProfile] = Field(default=UNSET, alias="networkProfile")


class UpdateNetworkProfileResultDict(TypedDict):
    network_profile: NotRequired[NetworkProfileDict]
