from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_selection_configuration import DeviceSelectionConfiguration, DeviceSelectionConfigurationDict
from .execution_configuration import ExecutionConfiguration, ExecutionConfigurationDict
from .schedule_run_configuration import ScheduleRunConfiguration, ScheduleRunConfigurationDict
from .schedule_run_test import ScheduleRunTest, ScheduleRunTestDict


class ScheduleRunRequest(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    """The ARN of the project for the run to be scheduled."""

    app_arn: Optional[str] = Field(default=UNSET, alias="appArn")
    """The ARN of an application package to run tests against, created with CreateUpload. See ListUploads."""

    device_pool_arn: Optional[str] = Field(default=UNSET, alias="devicePoolArn")
    """The ARN of the device pool for the run to be scheduled."""

    device_selection_configuration: Optional[DeviceSelectionConfiguration] = Field(
        default=UNSET, alias="deviceSelectionConfiguration"
    )
    name: Optional[str] = UNSET
    """The name for the run to be scheduled."""

    test: ScheduleRunTest
    configuration: Optional[ScheduleRunConfiguration] = UNSET
    execution_configuration: Optional[ExecutionConfiguration] = Field(default=UNSET, alias="executionConfiguration")


class ScheduleRunRequestDict(TypedDict):
    project_arn: str
    app_arn: NotRequired[str]
    device_pool_arn: NotRequired[str]
    device_selection_configuration: NotRequired[DeviceSelectionConfigurationDict]
    name: NotRequired[str]
    test: ScheduleRunTestDict
    configuration: NotRequired[ScheduleRunConfigurationDict]
    execution_configuration: NotRequired[ExecutionConfigurationDict]
