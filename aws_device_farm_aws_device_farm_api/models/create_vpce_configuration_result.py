from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpce_configuration import VpceConfiguration, VpceConfigurationDict


class CreateVpceConfigurationResult(SdkBaseModel):
    vpce_configuration: Optional[VpceConfiguration] = Field(default=UNSET, alias="vpceConfiguration")


class CreateVpceConfigurationResultDict(TypedDict):
    vpce_configuration: NotRequired[VpceConfigurationDict]
