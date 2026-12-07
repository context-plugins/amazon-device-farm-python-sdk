from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteVpceConfigurationRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the VPC endpoint configuration you want to delete."""


class DeleteVpceConfigurationRequestDict(TypedDict):
    arn: str
