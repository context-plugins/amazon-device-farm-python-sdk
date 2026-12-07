from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .test_grid_vpc_config import TestGridVpcConfig, TestGridVpcConfigDict


class TestGridProject(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN for the project."""

    name: Optional[str] = UNSET
    """A human-readable name for the project."""

    description: Optional[str] = UNSET
    """A human-readable description for the project."""

    vpc_config: Optional[TestGridVpcConfig] = Field(default=UNSET, alias="vpcConfig")
    created: Optional[RFC3339DateTime] = UNSET
    """When the project was created."""


class TestGridProjectDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    vpc_config: NotRequired[TestGridVpcConfigDict]
    created: NotRequired[RFC3339DateTime]
