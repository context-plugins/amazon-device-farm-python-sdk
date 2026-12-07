from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_incompatibility_message import TypeIncompatibilityMessageOrStr


class IncompatibilityMessage(SdkBaseModel):
    message: Optional[str] = UNSET
    """A message about the incompatibility."""

    type_: Optional[TypeIncompatibilityMessageOrStr] = Field(default=UNSET, alias="type")
    """The type of incompatibility. Allowed values include: ARN FORM_FACTOR (for example, phone or tablet) MANUFACTURER
    PLATFORM (for example, Android or iOS) REMOTE_ACCESS_ENABLED APPIUM_VERSION"""


class IncompatibilityMessageDict(TypedDict):
    message: NotRequired[str]
    type_: NotRequired[TypeIncompatibilityMessageOrStr]
