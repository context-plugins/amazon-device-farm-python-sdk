from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_create_upload_request import TypeCreateUploadRequestOrStr


class CreateUploadRequest(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    """The ARN of the project for the upload."""

    name: str
    """The upload's file name. The name should not contain any forward slashes (/). If you are uploading an iOS app, the
    file name must end with the .ipa extension. If you are uploading an Android app, the file name must end with the
    .apk extension. For all others, the file name must end with the .zip file extension."""

    type_: TypeCreateUploadRequestOrStr = Field(alias="type")
    """The upload's upload type. Must be one of the following values: ANDROID_APP IOS_APP WEB_APP EXTERNAL_DATA
    APPIUM_JAVA_JUNIT_TEST_PACKAGE APPIUM_JAVA_TESTNG_TEST_PACKAGE APPIUM_PYTHON_TEST_PACKAGE APPIUM_NODE_TEST_PACKAGE
    APPIUM_RUBY_TEST_PACKAGE APPIUM_WEB_JAVA_JUNIT_TEST_PACKAGE APPIUM_WEB_JAVA_TESTNG_TEST_PACKAGE
    APPIUM_WEB_PYTHON_TEST_PACKAGE APPIUM_WEB_NODE_TEST_PACKAGE APPIUM_WEB_RUBY_TEST_PACKAGE
    INSTRUMENTATION_TEST_PACKAGE XCTEST_TEST_PACKAGE XCTEST_UI_TEST_PACKAGE APPIUM_JAVA_JUNIT_TEST_SPEC
    APPIUM_JAVA_TESTNG_TEST_SPEC APPIUM_PYTHON_TEST_SPEC APPIUM_NODE_TEST_SPEC APPIUM_RUBY_TEST_SPE"""

    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    """The upload's content type (for example, application/octet-stream)."""


class CreateUploadRequestDict(TypedDict):
    project_arn: str
    name: str
    type_: TypeCreateUploadRequestOrStr
    content_type: NotRequired[str]
