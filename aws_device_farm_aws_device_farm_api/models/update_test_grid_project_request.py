from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_grid_vpc_config import TestGridVpcConfig, TestGridVpcConfigDict


class UpdateTestGridProjectRequest(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    """ARN of the project to update."""

    name: Optional[str] = UNSET
    """Human-readable name for the project."""

    description: Optional[str] = UNSET
    """Human-readable description for the project."""

    vpc_config: Optional[TestGridVpcConfig] = Field(default=UNSET, alias="vpcConfig")


class UpdateTestGridProjectRequestDict(TypedDict):
    project_arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    vpc_config: NotRequired[TestGridVpcConfigDict]
