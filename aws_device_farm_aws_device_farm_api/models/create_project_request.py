from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_variable import EnvironmentVariable, EnvironmentVariableDict
from .vpc_config import VpcConfig, VpcConfigDict


class CreateProjectRequest(SdkBaseModel):
    name: str
    """The project's name."""

    default_job_timeout_minutes: Optional[int] = Field(default=UNSET, alias="defaultJobTimeoutMinutes")
    """Sets the execution timeout value (in minutes) for a project. All test runs in this project use the specified
    execution timeout value unless overridden when scheduling a run."""

    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="vpcConfig")
    environment_variables: Optional[list[EnvironmentVariable]] = Field(default=UNSET, alias="environmentVariables")
    """A set of environment variables which are used by default for all runs in the project. These environment variables
    are applied to the test run during the execution of a test spec file. For more information about using test spec
    files, please see Custom test environments in AWS Device Farm."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """An IAM role to be assumed by the test host for all runs in the project."""


class CreateProjectRequestDict(TypedDict):
    name: str
    default_job_timeout_minutes: NotRequired[int]
    vpc_config: NotRequired[VpcConfigDict]
    environment_variables: NotRequired[list[EnvironmentVariableDict]]
    execution_role_arn: NotRequired[str]
