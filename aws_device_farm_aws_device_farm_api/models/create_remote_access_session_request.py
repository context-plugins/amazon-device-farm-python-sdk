from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_remote_access_session_configuration import (
    CreateRemoteAccessSessionConfiguration,
    CreateRemoteAccessSessionConfigurationDict,
)
from .enums.interaction_mode import InteractionModeOrStr


class CreateRemoteAccessSessionRequest(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    """The Amazon Resource Name (ARN) of the project for which you want to create a remote access session."""

    device_arn: str = Field(alias="deviceArn")
    """The ARN of the device for which you want to create a remote access session."""

    app_arn: Optional[str] = Field(default=UNSET, alias="appArn")
    """The Amazon Resource Name (ARN) of the app to create the remote access session."""

    instance_arn: Optional[str] = Field(default=UNSET, alias="instanceArn")
    """The Amazon Resource Name (ARN) of the device instance for which you want to create a remote access session."""

    name: Optional[str] = UNSET
    """The name of the remote access session to create."""

    configuration: Optional[CreateRemoteAccessSessionConfiguration] = UNSET
    interaction_mode: Optional[InteractionModeOrStr] = Field(default=UNSET, alias="interactionMode")
    """The interaction mode of the remote access session. Changing the interactive mode of remote access sessions is no
    longer available."""

    skip_app_resign: Optional[bool] = Field(default=UNSET, alias="skipAppResign")
    """When set to true, for private devices, Device Farm does not sign your app again. For public devices, Device Farm
    always signs your apps again. For more information on how Device Farm modifies your uploads during tests, see Do you
    modify my app?"""


class CreateRemoteAccessSessionRequestDict(TypedDict):
    project_arn: str
    device_arn: str
    app_arn: NotRequired[str]
    instance_arn: NotRequired[str]
    name: NotRequired[str]
    configuration: NotRequired[CreateRemoteAccessSessionConfigurationDict]
    interaction_mode: NotRequired[InteractionModeOrStr]
    skip_app_resign: NotRequired[bool]
