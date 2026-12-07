from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_offering_status import TypeOfferingStatusOrStr
from .offering import Offering, OfferingDict


class OfferingStatus(SdkBaseModel):
    type_: Optional[TypeOfferingStatusOrStr] = Field(default=UNSET, alias="type")
    """The type specified for the offering status."""

    offering: Optional[Offering] = UNSET
    quantity: Optional[int] = UNSET
    """The number of available devices in the offering."""

    effective_on: Optional[RFC3339DateTime] = Field(default=UNSET, alias="effectiveOn")
    """The date on which the offering is effective."""


class OfferingStatusDict(TypedDict):
    type_: NotRequired[TypeOfferingStatusOrStr]
    offering: NotRequired[OfferingDict]
    quantity: NotRequired[int]
    effective_on: NotRequired[RFC3339DateTime]
