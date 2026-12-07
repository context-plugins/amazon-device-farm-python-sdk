from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.platform_offering import PlatformOfferingOrStr
from .enums.type_offering import TypeOfferingOrStr
from .recurring_charge import RecurringCharge, RecurringChargeDict


class Offering(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID that corresponds to a device offering."""

    description: Optional[str] = UNSET
    """A string that describes the offering."""

    type_: Optional[TypeOfferingOrStr] = Field(default=UNSET, alias="type")
    """The type of offering (for example, RECURRING) for a device."""

    platform: Optional[PlatformOfferingOrStr] = UNSET
    """The platform of the device (for example, ANDROID or IOS)."""

    recurring_charges: Optional[list[RecurringCharge]] = Field(default=UNSET, alias="recurringCharges")
    """Specifies whether there are recurring charges for the offering."""


class OfferingDict(TypedDict):
    id: NotRequired[str]
    description: NotRequired[str]
    type_: NotRequired[TypeOfferingOrStr]
    platform: NotRequired[PlatformOfferingOrStr]
    recurring_charges: NotRequired[list[RecurringChargeDict]]
