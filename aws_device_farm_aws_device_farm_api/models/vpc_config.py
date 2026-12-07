from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VpcConfig(SdkBaseModel):
    security_group_ids: list[str] = Field(alias="securityGroupIds")
    """An array of one or more security groups IDs in your Amazon VPC."""

    subnet_ids: list[str] = Field(alias="subnetIds")
    """An array of one or more subnet IDs in your Amazon VPC."""

    vpc_id: str = Field(alias="vpcId")
    """The ID of the Amazon VPC."""


class VpcConfigDict(TypedDict):
    security_group_ids: list[str]
    subnet_ids: list[str]
    vpc_id: str
