from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) of the resource or resources to which to add tags. You can associate tags with the
    following Device Farm resources: PROJECT, TESTGRID_PROJECT, RUN, NETWORK_PROFILE, INSTANCE_PROFILE, DEVICE_INSTANCE,
    SESSION, DEVICE_POOL, DEVICE, and VPCE_CONFIGURATION."""

    tags: list[TagModel] = Field(alias="Tags")
    """The tags to add to the resource. A tag is an array of key-value pairs. Tag keys can have a maximum character
    length of 128 characters. Tag values can have a maximum length of 256 characters."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
