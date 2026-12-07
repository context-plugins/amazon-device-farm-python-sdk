from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.category import CategoryOrStr
from .enums.status_upload import StatusUploadOrStr
from .enums.type_upload import TypeUploadOrStr


class Upload(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The upload's ARN."""

    name: Optional[str] = UNSET
    """The upload's file name."""

    created: Optional[RFC3339DateTime] = UNSET
    """When the upload was created."""

    type_: Optional[TypeUploadOrStr] = Field(default=UNSET, alias="type")
    """The upload's type. Must be one of the following values: ANDROID_APP IOS_APP WEB_APP EXTERNAL_DATA
    APPIUM_JAVA_JUNIT_TEST_PACKAGE APPIUM_JAVA_TESTNG_TEST_PACKAGE APPIUM_PYTHON_TEST_PACKAGE APPIUM_NODE_TEST_PACKAGE
    APPIUM_RUBY_TEST_PACKAGE APPIUM_WEB_JAVA_JUNIT_TEST_PACKAGE APPIUM_WEB_JAVA_TESTNG_TEST_PACKAGE
    APPIUM_WEB_PYTHON_TEST_PACKAGE APPIUM_WEB_NODE_TEST_PACKAGE APPIUM_WEB_RUBY_TEST_PACKAGE
    INSTRUMENTATION_TEST_PACKAGE XCTEST_TEST_PACKAGE XCTEST_UI_TEST_PACKAGE APPIUM_JAVA_JUNIT_TEST_SPEC
    APPIUM_JAVA_TESTNG_TEST_SPEC APPIUM_PYTHON_TEST_SPEC APPIUM_NODE_TEST_SPEC APPIUM_RUBY_TEST_SPEC APPIU"""

    status: Optional[StatusUploadOrStr] = UNSET
    """The upload's status. Must be one of the following values: FAILED INITIALIZED PROCESSING SUCCEEDED"""

    url: Optional[str] = UNSET
    """The presigned Amazon S3 URL that was used to store a file using a PUT request."""

    metadata: Optional[str] = UNSET
    """The upload's metadata. For example, for Android, this contains information that is parsed from the manifest and
    is displayed in the AWS Device Farm console after the associated app is uploaded."""

    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    """The upload's content type (for example, application/octet-stream)."""

    message: Optional[str] = UNSET
    """A message about the upload's result."""

    category: Optional[CategoryOrStr] = UNSET
    """The upload's category. Allowed values include: CURATED: An upload managed by AWS Device Farm. PRIVATE: An upload
    managed by the AWS Device Farm customer."""


class UploadDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    created: NotRequired[RFC3339DateTime]
    type_: NotRequired[TypeUploadOrStr]
    status: NotRequired[StatusUploadOrStr]
    url: NotRequired[str]
    metadata: NotRequired[str]
    content_type: NotRequired[str]
    message: NotRequired[str]
    category: NotRequired[CategoryOrStr]
