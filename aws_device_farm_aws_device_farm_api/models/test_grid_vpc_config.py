from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TestGridVpcConfig(SdkBaseModel):
    security_group_ids: list[str] = Field(alias="securityGroupIds")
    """A list of VPC security group IDs in your Amazon VPC."""

    subnet_ids: list[str] = Field(alias="subnetIds")
    """A list of VPC subnet IDs in your Amazon VPC."""

    vpc_id: str = Field(alias="vpcId")
    """The ID of the Amazon VPC."""


class TestGridVpcConfigDict(TypedDict):
    security_group_ids: list[str]
    subnet_ids: list[str]
    vpc_id: str
