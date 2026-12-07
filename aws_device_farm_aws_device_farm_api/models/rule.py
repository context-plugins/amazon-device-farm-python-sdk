from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute import AttributeOrStr
from .enums.operator import OperatorOrStr


class Rule(SdkBaseModel):
    attribute: Optional[AttributeOrStr] = UNSET
    r"""The rule's stringified attribute. For example, specify the value as "\"abc\"". The supported operators for each
    attribute are provided in the following list. APPIUM_VERSION The Appium version for the test. Supported operators:
    CONTAINS ARN The Amazon Resource Name (ARN) of the device (for example,
    arn:aws:devicefarm:us-west-2::device:12345Example. Supported operators: EQUALS, IN, NOT_IN AVAILABILITY The current
    availability of the device. Valid values are AVAILABLE, HIGHLY_AVAILABLE, BUSY, or TEMPORARY_NOT_AVAILABLE.
    Supported operators: EQUALS FLEET_TYPE The fleet type. Valid values are PUBLI"""

    operator: Optional[OperatorOrStr] = UNSET
    """Specifies how Device Farm compares the rule's attribute to the value. For the operators that are supported by
    each attribute, see the attribute descriptions."""

    value: Optional[str] = UNSET
    """The rule's value."""


class RuleDict(TypedDict):
    attribute: NotRequired[AttributeOrStr]
    operator: NotRequired[OperatorOrStr]
    value: NotRequired[str]
