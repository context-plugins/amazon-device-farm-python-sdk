from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_list_device_pools_request import TypeListDevicePoolsRequestOrStr


class ListDevicePoolsRequest(SdkBaseModel):
    arn: str
    """The project ARN."""

    type_: Optional[TypeListDevicePoolsRequestOrStr] = Field(default=UNSET, alias="type")
    """The device pools' type. Allowed values include: CURATED: A device pool that is created and managed by AWS Device
    Farm. PRIVATE: A device pool that is created and managed by the device pool developer."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous call to this operation, which can be used to return the next
    set of items in the list."""


class ListDevicePoolsRequestDict(TypedDict):
    arn: str
    type_: NotRequired[TypeListDevicePoolsRequestOrStr]
    next_token: NotRequired[str]
