from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_sample import TypeSampleOrStr


class Sample(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The sample's ARN."""

    type_: Optional[TypeSampleOrStr] = Field(default=UNSET, alias="type")
    """The sample's type. Must be one of the following values: CPU: A CPU sample type. This is expressed as the app
    processing CPU time (including child processes) as reported by process, as a percentage. MEMORY: A memory usage
    sample type. This is expressed as the total proportional set size of an app process, in kilobytes.
    NATIVE_AVG_DRAWTIME NATIVE_FPS NATIVE_FRAMES NATIVE_MAX_DRAWTIME NATIVE_MIN_DRAWTIME OPENGL_AVG_DRAWTIME OPENGL_FPS
    OPENGL_FRAMES OPENGL_MAX_DRAWTIME OPENGL_MIN_DRAWTIME RX RX_RATE: The total number of bytes per second (TCP and UDP)
    that are sent, by app process. THREADS: A threa"""

    url: Optional[str] = UNSET
    """The presigned Amazon S3 URL that can be used with a GET request to download the sample's file."""


class SampleDict(TypedDict):
    arn: NotRequired[str]
    type_: NotRequired[TypeSampleOrStr]
    url: NotRequired[str]
