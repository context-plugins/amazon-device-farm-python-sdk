from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Location(SdkBaseModel):
    latitude: float
    """The latitude."""

    longitude: float
    """The longitude."""


class LocationDict(TypedDict):
    latitude: float
    longitude: float
