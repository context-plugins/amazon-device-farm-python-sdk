from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .device import Device, DeviceDict
from .device_minutes import DeviceMinutes, DeviceMinutesDict
from .device_proxy import DeviceProxy, DeviceProxyDict
from .enums.billing_method_remote_access_session import BillingMethodRemoteAccessSessionOrStr
from .enums.interaction_mode import InteractionModeOrStr
from .enums.result import ResultOrStr
from .enums.status import StatusOrStr
from .remote_access_endpoints import RemoteAccessEndpoints, RemoteAccessEndpointsDict
from .vpc_config import VpcConfig, VpcConfigDict


class RemoteAccessSession(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the remote access session."""

    name: Optional[str] = UNSET
    """The name of the remote access session."""

    created: Optional[RFC3339DateTime] = UNSET
    """The date and time the remote access session was created."""

    status: Optional[StatusOrStr] = UNSET
    """The status of the remote access session. Can be any of the following: PENDING. PENDING_CONCURRENCY.
    PENDING_DEVICE. PROCESSING. SCHEDULING. PREPARING. RUNNING. COMPLETED. STOPPING."""

    result: Optional[ResultOrStr] = UNSET
    """The result of the remote access session. Can be any of the following: PENDING. PASSED. WARNED. FAILED. SKIPPED.
    ERRORED. STOPPED."""

    message: Optional[str] = UNSET
    """A message about the remote access session."""

    started: Optional[RFC3339DateTime] = UNSET
    """The date and time the remote access session was started."""

    stopped: Optional[RFC3339DateTime] = UNSET
    """The date and time the remote access session was stopped."""

    device: Optional[Device] = UNSET
    instance_arn: Optional[str] = Field(default=UNSET, alias="instanceArn")
    """The ARN of the instance."""

    billing_method: Optional[BillingMethodRemoteAccessSessionOrStr] = Field(default=UNSET, alias="billingMethod")
    """The billing method of the remote access session. Possible values include METERED or UNMETERED. For more
    information about metered devices, see AWS Device Farm terminology."""

    device_minutes: Optional[DeviceMinutes] = Field(default=UNSET, alias="deviceMinutes")
    endpoint: Optional[str] = UNSET
    """The endpoint for the remote access session. This field is deprecated, and is replaced by the new
    endpoints.interactiveEndpoint field."""

    device_udid: Optional[str] = Field(default=UNSET, alias="deviceUdid")
    """Unique device identifier for the remote device. Only returned if remote debugging is enabled for the remote
    access session. Remote debugging is no longer supported."""

    interaction_mode: Optional[InteractionModeOrStr] = Field(default=UNSET, alias="interactionMode")
    """The interaction mode of the remote access session. Changing the interactive mode of remote access sessions is no
    longer available."""

    skip_app_resign: Optional[bool] = Field(default=UNSET, alias="skipAppResign")
    """When set to true, for private devices, Device Farm does not sign your app again. For public devices, Device Farm
    always signs your apps again. For more information about how Device Farm re-signs your apps, see Do you modify my
    app? in the AWS Device Farm FAQs."""

    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="vpcConfig")
    device_proxy: Optional[DeviceProxy] = Field(default=UNSET, alias="deviceProxy")
    app_upload: Optional[str] = Field(default=UNSET, alias="appUpload")
    """The ARN for the app to be installed onto your device."""

    endpoints: Optional[RemoteAccessEndpoints] = UNSET


class RemoteAccessSessionDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    created: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusOrStr]
    result: NotRequired[ResultOrStr]
    message: NotRequired[str]
    started: NotRequired[RFC3339DateTime]
    stopped: NotRequired[RFC3339DateTime]
    device: NotRequired[DeviceDict]
    instance_arn: NotRequired[str]
    billing_method: NotRequired[BillingMethodRemoteAccessSessionOrStr]
    device_minutes: NotRequired[DeviceMinutesDict]
    endpoint: NotRequired[str]
    device_udid: NotRequired[str]
    interaction_mode: NotRequired[InteractionModeOrStr]
    skip_app_resign: NotRequired[bool]
    vpc_config: NotRequired[VpcConfigDict]
    device_proxy: NotRequired[DeviceProxyDict]
    app_upload: NotRequired[str]
    endpoints: NotRequired[RemoteAccessEndpointsDict]
