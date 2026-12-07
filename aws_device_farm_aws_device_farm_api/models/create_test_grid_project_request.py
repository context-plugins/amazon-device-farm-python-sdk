from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_grid_vpc_config import TestGridVpcConfig, TestGridVpcConfigDict


class CreateTestGridProjectRequest(SdkBaseModel):
    name: str
    """Human-readable name of the Selenium testing project."""

    description: Optional[str] = UNSET
    """Human-readable description of the project."""

    vpc_config: Optional[TestGridVpcConfig] = Field(default=UNSET, alias="vpcConfig")


class CreateTestGridProjectRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    vpc_config: NotRequired[TestGridVpcConfigDict]
