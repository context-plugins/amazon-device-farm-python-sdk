from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpce_configuration import VpceConfiguration, VpceConfigurationDict


class UpdateVpceConfigurationResult(SdkBaseModel):
    vpce_configuration: Optional[VpceConfiguration] = Field(default=UNSET, alias="vpceConfiguration")


class UpdateVpceConfigurationResultDict(TypedDict):
    vpce_configuration: NotRequired[VpceConfigurationDict]
