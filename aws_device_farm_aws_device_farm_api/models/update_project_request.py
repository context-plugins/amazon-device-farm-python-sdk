from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_variable import EnvironmentVariable, EnvironmentVariableDict
from .vpc_config import VpcConfig, VpcConfigDict


class UpdateProjectRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the project whose name to update."""

    name: Optional[str] = UNSET
    """A string that represents the new name of the project that you are updating."""

    default_job_timeout_minutes: Optional[int] = Field(default=UNSET, alias="defaultJobTimeoutMinutes")
    """The number of minutes a test run in the project executes before it times out."""

    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="vpcConfig")
    environment_variables: Optional[list[EnvironmentVariable]] = Field(default=UNSET, alias="environmentVariables")
    """A set of environment variables which are used by default for all runs in the project. These environment variables
    are applied to the test run during the execution of a test spec file. For more information about using test spec
    files, please see Custom test environments in AWS Device Farm."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """An IAM role to be assumed by the test host for all runs in the project."""


class UpdateProjectRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    default_job_timeout_minutes: NotRequired[int]
    vpc_config: NotRequired[VpcConfigDict]
    environment_variables: NotRequired[list[EnvironmentVariableDict]]
    execution_role_arn: NotRequired[str]
