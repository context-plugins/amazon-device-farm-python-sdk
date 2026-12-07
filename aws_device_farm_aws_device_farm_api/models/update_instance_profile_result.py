from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_profile import InstanceProfile, InstanceProfileDict


class UpdateInstanceProfileResult(SdkBaseModel):
    instance_profile: Optional[InstanceProfile] = Field(default=UNSET, alias="instanceProfile")


class UpdateInstanceProfileResultDict(TypedDict):
    instance_profile: NotRequired[InstanceProfileDict]
