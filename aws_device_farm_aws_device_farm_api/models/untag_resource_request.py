from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) of the resource or resources from which to delete tags. You can associate tags
    with the following Device Farm resources: PROJECT, TESTGRID_PROJECT, RUN, NETWORK_PROFILE, INSTANCE_PROFILE,
    DEVICE_INSTANCE, SESSION, DEVICE_POOL, DEVICE, and VPCE_CONFIGURATION."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The keys of the tags to be removed."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
