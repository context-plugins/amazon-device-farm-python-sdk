from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .environment_variable import EnvironmentVariable, EnvironmentVariableDict
from .vpc_config import VpcConfig, VpcConfigDict


class Project(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The project's ARN."""

    name: Optional[str] = UNSET
    """The project's name."""

    default_job_timeout_minutes: Optional[int] = Field(default=UNSET, alias="defaultJobTimeoutMinutes")
    """The default number of minutes (at the project level) a test run executes before it times out. The default value
    is 150 minutes."""

    created: Optional[RFC3339DateTime] = UNSET
    """When the project was created."""

    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="vpcConfig")
    environment_variables: Optional[list[EnvironmentVariable]] = Field(default=UNSET, alias="environmentVariables")
    """Environment variables associated with the project."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The IAM execution role associated with the project."""


class ProjectDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    default_job_timeout_minutes: NotRequired[int]
    created: NotRequired[RFC3339DateTime]
    vpc_config: NotRequired[VpcConfigDict]
    environment_variables: NotRequired[list[EnvironmentVariableDict]]
    execution_role_arn: NotRequired[str]
