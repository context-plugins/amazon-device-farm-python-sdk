from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpce_configuration import VpceConfiguration, VpceConfigurationDict


class ListVpceConfigurationsResult(SdkBaseModel):
    vpce_configurations: Optional[list[VpceConfiguration]] = Field(default=UNSET, alias="vpceConfigurations")
    """An array of VPCEConfiguration objects that contain information about your VPC endpoint configuration."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class ListVpceConfigurationsResultDict(TypedDict):
    vpce_configurations: NotRequired[list[VpceConfigurationDict]]
    next_token: NotRequired[str]
