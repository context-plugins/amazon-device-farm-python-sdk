from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateVpceConfigurationRequest(SdkBaseModel):
    vpce_configuration_name: str = Field(alias="vpceConfigurationName")
    """The friendly name you give to your VPC endpoint configuration, to manage your configurations more easily."""

    vpce_service_name: str = Field(alias="vpceServiceName")
    """The name of the VPC endpoint service running in your AWS account that you want Device Farm to test."""

    service_dns_name: str = Field(alias="serviceDnsName")
    """The DNS name of the service running in your VPC that you want Device Farm to test."""

    vpce_configuration_description: Optional[str] = Field(default=UNSET, alias="vpceConfigurationDescription")
    """An optional description that provides details about your VPC endpoint configuration."""


class CreateVpceConfigurationRequestDict(TypedDict):
    vpce_configuration_name: str
    vpce_service_name: str
    service_dns_name: str
    vpce_configuration_description: NotRequired[str]
