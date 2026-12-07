from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cpu import Cpu, CpuDict
from .device_instance import DeviceInstance, DeviceInstanceDict
from .enums.availability import AvailabilityOrStr
from .enums.form_factor import FormFactorOrStr
from .enums.platform import PlatformOrStr
from .resolution import Resolution, ResolutionDict


class Device(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The device's ARN."""

    name: Optional[str] = UNSET
    """The device's display name."""

    manufacturer: Optional[str] = UNSET
    """The device's manufacturer name."""

    model: Optional[str] = UNSET
    """The device's model name."""

    model_id: Optional[str] = Field(default=UNSET, alias="modelId")
    """The device's model ID."""

    form_factor: Optional[FormFactorOrStr] = Field(default=UNSET, alias="formFactor")
    """The device's form factor. Allowed values include: PHONE TABLET"""

    platform: Optional[PlatformOrStr] = UNSET
    """The device's platform. Allowed values include: ANDROID IOS"""

    os: Optional[str] = UNSET
    """The device's operating system type."""

    cpu: Optional[Cpu] = UNSET
    resolution: Optional[Resolution] = UNSET
    heap_size: Optional[int] = Field(default=UNSET, alias="heapSize")
    """The device's heap size, expressed in bytes."""

    memory: Optional[int] = UNSET
    """The device's total memory size, expressed in bytes."""

    image: Optional[str] = UNSET
    """The device's image name."""

    carrier: Optional[str] = UNSET
    """The device's carrier."""

    radio: Optional[str] = UNSET
    """The device's radio."""

    remote_access_enabled: Optional[bool] = Field(default=UNSET, alias="remoteAccessEnabled")
    """Specifies whether remote access has been enabled for the specified device."""

    remote_debug_enabled: Optional[bool] = Field(default=UNSET, alias="remoteDebugEnabled")
    """This flag is set to true if remote debugging is enabled for the device. Remote debugging is no longer
    supported."""

    fleet_type: Optional[str] = Field(default=UNSET, alias="fleetType")
    """The type of fleet to which this device belongs. Possible values are PRIVATE and PUBLIC."""

    fleet_name: Optional[str] = Field(default=UNSET, alias="fleetName")
    """The name of the fleet to which this device belongs."""

    instances: Optional[list[DeviceInstance]] = UNSET
    """The instances that belong to this device."""

    availability: Optional[AvailabilityOrStr] = UNSET
    """Indicates how likely a device is available for a test run. Currently available in the ListDevices and GetDevice
    API methods."""


class DeviceDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    manufacturer: NotRequired[str]
    model: NotRequired[str]
    model_id: NotRequired[str]
    form_factor: NotRequired[FormFactorOrStr]
    platform: NotRequired[PlatformOrStr]
    os: NotRequired[str]
    cpu: NotRequired[CpuDict]
    resolution: NotRequired[ResolutionDict]
    heap_size: NotRequired[int]
    memory: NotRequired[int]
    image: NotRequired[str]
    carrier: NotRequired[str]
    radio: NotRequired[str]
    remote_access_enabled: NotRequired[bool]
    remote_debug_enabled: NotRequired[bool]
    fleet_type: NotRequired[str]
    fleet_name: NotRequired[str]
    instances: NotRequired[list[DeviceInstanceDict]]
    availability: NotRequired[AvailabilityOrStr]
