from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.attribute_device_filter import AttributeDeviceFilterOrStr
from .enums.operator_device_filter import OperatorDeviceFilterOrStr


class DeviceFilter(SdkBaseModel):
    attribute: AttributeDeviceFilterOrStr
    """The aspect of a device such as platform or model used as the selection criteria in a device filter. The supported
    operators for each attribute are provided in the following list. ARN The Amazon Resource Name (ARN) of the device
    (for example, arn:aws:devicefarm:us-west-2::device:12345Example). Supported operators: EQUALS, IN, NOT_IN PLATFORM
    The device platform. Valid values are ANDROID or IOS. Supported operators: EQUALS OS_VERSION The operating system
    version (for example, 10.3.2). Supported operators: EQUALS, GREATER_THAN, GREATER_THAN_OR_EQUALS, IN, LESS_THAN,
    LESS_THAN_OR_EQUALS, NOT_IN MO"""

    operator: OperatorDeviceFilterOrStr
    """Specifies how Device Farm compares the filter's attribute to the value. See the attribute descriptions."""

    values: list[str]
    """An array of one or more filter values used in a device filter. Operator Values The IN and NOT_IN operators can
    take a values array that has more than one element. The other operators require an array with a single element.
    Attribute Values The PLATFORM attribute can be set to ANDROID or IOS. The AVAILABILITY attribute can be set to
    AVAILABLE, HIGHLY_AVAILABLE, BUSY, or TEMPORARY_NOT_AVAILABLE. The FORM_FACTOR attribute can be set to PHONE or
    TABLET. The FLEET_TYPE attribute can be set to PUBLIC or PRIVATE."""


class DeviceFilterDict(TypedDict):
    attribute: AttributeDeviceFilterOrStr
    operator: OperatorDeviceFilterOrStr
    values: list[str]
