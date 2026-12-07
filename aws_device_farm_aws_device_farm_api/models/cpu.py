from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Cpu(SdkBaseModel):
    frequency: Optional[str] = UNSET
    """The CPU's frequency."""

    architecture: Optional[str] = UNSET
    """The CPU's architecture (for example, x86 or ARM)."""

    clock: Optional[float] = UNSET
    """The clock speed of the device's CPU, expressed in hertz (Hz). For example, a 1.2 GHz CPU is expressed as
    1200000000."""


class CpuDict(TypedDict):
    frequency: NotRequired[str]
    architecture: NotRequired[str]
    clock: NotRequired[float]
