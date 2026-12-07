from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_curated import TypeCuratedOrStr


class UpdateNetworkProfileRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the project for which you want to update network profile settings."""

    name: Optional[str] = UNSET
    """The name of the network profile about which you are returning information."""

    description: Optional[str] = UNSET
    """The description of the network profile about which you are returning information."""

    type_: Optional[TypeCuratedOrStr] = Field(default=UNSET, alias="type")
    """The type of network profile to return information about. Valid values are listed here."""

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


class UpdateNetworkProfileRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    type_: NotRequired[TypeCuratedOrStr]
    uplink_bandwidth_bits: NotRequired[int]
    downlink_bandwidth_bits: NotRequired[int]
    uplink_delay_ms: NotRequired[int]
    downlink_delay_ms: NotRequired[int]
    uplink_jitter_ms: NotRequired[int]
    downlink_jitter_ms: NotRequired[int]
    uplink_loss_percent: NotRequired[int]
    downlink_loss_percent: NotRequired[int]
