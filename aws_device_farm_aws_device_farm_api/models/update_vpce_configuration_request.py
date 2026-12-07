from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateVpceConfigurationRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the VPC endpoint configuration you want to update."""

    vpce_configuration_name: Optional[str] = Field(default=UNSET, alias="vpceConfigurationName")
    """The friendly name you give to your VPC endpoint configuration to manage your configurations more easily."""

    vpce_service_name: Optional[str] = Field(default=UNSET, alias="vpceServiceName")
    """The name of the VPC endpoint service running in your AWS account that you want Device Farm to test."""

    service_dns_name: Optional[str] = Field(default=UNSET, alias="serviceDnsName")
    """The DNS (domain) name used to connect to your private service in your VPC. The DNS name must not already be in
    use on the internet."""

    vpce_configuration_description: Optional[str] = Field(default=UNSET, alias="vpceConfigurationDescription")
    """An optional description that provides details about your VPC endpoint configuration."""


class UpdateVpceConfigurationRequestDict(TypedDict):
    arn: str
    vpce_configuration_name: NotRequired[str]
    vpce_service_name: NotRequired[str]
    service_dns_name: NotRequired[str]
    vpce_configuration_description: NotRequired[str]
