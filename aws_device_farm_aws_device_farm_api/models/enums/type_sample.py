from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSample(str, Enum):
    """The sample's type. Must be one of the following values: CPU: A CPU sample type. This is expressed as the app
    processing CPU time (including child processes) as reported by process, as a percentage. MEMORY: A memory usage
    sample type. This is expressed as the total proportional set size of an app process, in kilobytes.
    NATIVE_AVG_DRAWTIME NATIVE_FPS NATIVE_FRAMES NATIVE_MAX_DRAWTIME NATIVE_MIN_DRAWTIME OPENGL_AVG_DRAWTIME OPENGL_FPS
    OPENGL_FRAMES OPENGL_MAX_DRAWTIME OPENGL_MIN_DRAWTIME RX RX_RATE: The total number of bytes per second (TCP and UDP)
    that are sent, by app process. THREADS: A threa"""

    CPU = "CPU"
    MEMORY = "MEMORY"
    THREADS = "THREADS"
    RX_RATE = "RX_RATE"
    TX_RATE = "TX_RATE"
    RX = "RX"
    TX = "TX"
    NATIVE_FRAMES = "NATIVE_FRAMES"
    NATIVE_FPS = "NATIVE_FPS"
    NATIVE_MIN_DRAWTIME = "NATIVE_MIN_DRAWTIME"
    NATIVE_AVG_DRAWTIME = "NATIVE_AVG_DRAWTIME"
    NATIVE_MAX_DRAWTIME = "NATIVE_MAX_DRAWTIME"
    OPENGL_FRAMES = "OPENGL_FRAMES"
    OPENGL_FPS = "OPENGL_FPS"
    OPENGL_MIN_DRAWTIME = "OPENGL_MIN_DRAWTIME"
    OPENGL_AVG_DRAWTIME = "OPENGL_AVG_DRAWTIME"
    OPENGL_MAX_DRAWTIME = "OPENGL_MAX_DRAWTIME"

    __str__ = str.__str__


TypeSampleOrStr: TypeAlias = Annotated[TypeSample | str, open_enum_validator(TypeSample)]
