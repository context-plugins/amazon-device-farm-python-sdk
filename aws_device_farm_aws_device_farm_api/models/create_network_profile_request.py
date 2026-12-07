from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_create_network_profile_request import TypeCreateNetworkProfileRequestOrStr


class CreateNetworkProfileRequest(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    """The Amazon Resource Name (ARN) of the project for which you want to create a network profile."""

    name: str
    """The name for the new network profile."""

    description: Optional[str] = UNSET
    """The description of the network profile."""

    type_: Optional[TypeCreateNetworkProfileRequestOrStr] = Field(default=UNSET, alias="type")
    """The type of network profile to create. Valid values are listed here."""

    uplink_bandwidth_bits: Optional[int] = Field(default=UNSET, alias="uplinkBandwidthBits")
    """The data throughput rate in bits per second, as an integer from 0 to 104857600."""

    downlink_bandwidth_bits: Optional[int] = Field(default=UNSET, alias="downlinkBandwidthBits")
    """The data throughput rate in bits per second, as an integer from 0 to 104857600."""

    uplink_delay_ms: Optional[int] = Field(default=UNSET, alias="uplinkDelayMs")
    """Delay time for all packets to destination in milliseconds as an integer from 0 to 2000."""

    downlink_delay_ms: Optional[int] = Field(default=UNSET, alias="downlinkDelayMs")
    """Delay time for all packets to destination in milliseconds as an integer from 0 to 2000."""

    uplink_jitter_ms: Optional[int] = Field(default=UNSET, alias="uplinkJitterMs")
    """Time variation in the delay of received packets in milliseconds as an integer from 0 to 2000."""

    downlink_jitter_ms: Optional[int] = Field(default=UNSET, alias="downlinkJitterMs")
    """Time variation in the delay of received packets in milliseconds as an integer from 0 to 2000."""

    uplink_loss_percent: Optional[int] = Field(default=UNSET, alias="uplinkLossPercent")
    """Proportion of transmitted packets that fail to arrive from 0 to 100 percent."""

    downlink_loss_percent: Optional[int] = Field(default=UNSET, alias="downlinkLossPercent")
    """Proportion of received packets that fail to arrive from 0 to 100 percent."""


class CreateNetworkProfileRequestDict(TypedDict):
    project_arn: str
    name: str
    description: NotRequired[str]
    type_: NotRequired[TypeCreateNetworkProfileRequestOrStr]
    uplink_bandwidth_bits: NotRequired[int]
    downlink_bandwidth_bits: NotRequired[int]
    uplink_delay_ms: NotRequired[int]
    downlink_delay_ms: NotRequired[int]
    uplink_jitter_ms: NotRequired[int]
    downlink_jitter_ms: NotRequired[int]
    uplink_loss_percent: NotRequired[int]
    downlink_loss_percent: NotRequired[int]
