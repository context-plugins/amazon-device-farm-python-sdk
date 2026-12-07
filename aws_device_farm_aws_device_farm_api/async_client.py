from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType
from uuid import UUID, uuid4

from typing_extensions import Self

from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAwsDeviceFarmAwsDeviceFarmApiClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiResult,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    SecuredRawResponse,
    UnconfiguredAuthScheme,
    async_empty_response,
    param,
    unwrap,
)
from .errors.create_device_pool_error import CreateDevicePoolErrorBody, create_device_pool_error_mapper
from .errors.create_instance_profile_error import CreateInstanceProfileErrorBody, create_instance_profile_error_mapper
from .errors.create_network_profile_error import CreateNetworkProfileErrorBody, create_network_profile_error_mapper
from .errors.create_project_error import CreateProjectErrorBody, create_project_error_mapper
from .errors.create_remote_access_session_error import (
    CreateRemoteAccessSessionErrorBody,
    create_remote_access_session_error_mapper,
)
from .errors.create_test_grid_project_error import CreateTestGridProjectErrorBody, create_test_grid_project_error_mapper
from .errors.create_test_grid_url_error import CreateTestGridUrlErrorBody, create_test_grid_url_error_mapper
from .errors.create_upload_error import CreateUploadErrorBody, create_upload_error_mapper
from .errors.create_vpce_configuration_error import (
    CreateVpceConfigurationErrorBody,
    create_vpce_configuration_error_mapper,
)
from .errors.delete_device_pool_error import DeleteDevicePoolErrorBody, delete_device_pool_error_mapper
from .errors.delete_instance_profile_error import DeleteInstanceProfileErrorBody, delete_instance_profile_error_mapper
from .errors.delete_network_profile_error import DeleteNetworkProfileErrorBody, delete_network_profile_error_mapper
from .errors.delete_project_error import DeleteProjectErrorBody, delete_project_error_mapper
from .errors.delete_remote_access_session_error import (
    DeleteRemoteAccessSessionErrorBody,
    delete_remote_access_session_error_mapper,
)
from .errors.delete_run_error import DeleteRunErrorBody, delete_run_error_mapper
from .errors.delete_test_grid_project_error import DeleteTestGridProjectErrorBody, delete_test_grid_project_error_mapper
from .errors.delete_upload_error import DeleteUploadErrorBody, delete_upload_error_mapper
from .errors.delete_vpce_configuration_error import (
    DeleteVpceConfigurationErrorBody,
    delete_vpce_configuration_error_mapper,
)
from .errors.get_account_settings_error import GetAccountSettingsErrorBody, get_account_settings_error_mapper
from .errors.get_device_error import GetDeviceErrorBody, get_device_error_mapper
from .errors.get_device_instance_error import GetDeviceInstanceErrorBody, get_device_instance_error_mapper
from .errors.get_device_pool_compatibility_error import (
    GetDevicePoolCompatibilityErrorBody,
    get_device_pool_compatibility_error_mapper,
)
from .errors.get_device_pool_error import GetDevicePoolErrorBody, get_device_pool_error_mapper
from .errors.get_instance_profile_error import GetInstanceProfileErrorBody, get_instance_profile_error_mapper
from .errors.get_job_error import GetJobErrorBody, get_job_error_mapper
from .errors.get_network_profile_error import GetNetworkProfileErrorBody, get_network_profile_error_mapper
from .errors.get_offering_status_error import GetOfferingStatusErrorBody, get_offering_status_error_mapper
from .errors.get_project_error import GetProjectErrorBody, get_project_error_mapper
from .errors.get_remote_access_session_error import (
    GetRemoteAccessSessionErrorBody,
    get_remote_access_session_error_mapper,
)
from .errors.get_run_error import GetRunErrorBody, get_run_error_mapper
from .errors.get_suite_error import GetSuiteErrorBody, get_suite_error_mapper
from .errors.get_test_error import GetTestErrorBody, get_test_error_mapper
from .errors.get_test_grid_project_error import GetTestGridProjectErrorBody, get_test_grid_project_error_mapper
from .errors.get_test_grid_session_error import GetTestGridSessionErrorBody, get_test_grid_session_error_mapper
from .errors.get_upload_error import GetUploadErrorBody, get_upload_error_mapper
from .errors.get_vpce_configuration_error import GetVpceConfigurationErrorBody, get_vpce_configuration_error_mapper
from .errors.install_to_remote_access_session_error import (
    InstallToRemoteAccessSessionErrorBody,
    install_to_remote_access_session_error_mapper,
)
from .errors.list_artifacts_error import ListArtifactsErrorBody, list_artifacts_error_mapper
from .errors.list_device_instances_error import ListDeviceInstancesErrorBody, list_device_instances_error_mapper
from .errors.list_device_pools_error import ListDevicePoolsErrorBody, list_device_pools_error_mapper
from .errors.list_devices_error import ListDevicesErrorBody, list_devices_error_mapper
from .errors.list_instance_profiles_error import ListInstanceProfilesErrorBody, list_instance_profiles_error_mapper
from .errors.list_jobs_error import ListJobsErrorBody, list_jobs_error_mapper
from .errors.list_network_profiles_error import ListNetworkProfilesErrorBody, list_network_profiles_error_mapper
from .errors.list_offering_promotions_error import (
    ListOfferingPromotionsErrorBody,
    list_offering_promotions_error_mapper,
)
from .errors.list_offering_transactions_error import (
    ListOfferingTransactionsErrorBody,
    list_offering_transactions_error_mapper,
)
from .errors.list_offerings_error import ListOfferingsErrorBody, list_offerings_error_mapper
from .errors.list_projects_error import ListProjectsErrorBody, list_projects_error_mapper
from .errors.list_remote_access_sessions_error import (
    ListRemoteAccessSessionsErrorBody,
    list_remote_access_sessions_error_mapper,
)
from .errors.list_runs_error import ListRunsErrorBody, list_runs_error_mapper
from .errors.list_samples_error import ListSamplesErrorBody, list_samples_error_mapper
from .errors.list_suites_error import ListSuitesErrorBody, list_suites_error_mapper
from .errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from .errors.list_test_grid_projects_error import ListTestGridProjectsErrorBody, list_test_grid_projects_error_mapper
from .errors.list_test_grid_session_actions_error import (
    ListTestGridSessionActionsErrorBody,
    list_test_grid_session_actions_error_mapper,
)
from .errors.list_test_grid_session_artifacts_error import (
    ListTestGridSessionArtifactsErrorBody,
    list_test_grid_session_artifacts_error_mapper,
)
from .errors.list_test_grid_sessions_error import ListTestGridSessionsErrorBody, list_test_grid_sessions_error_mapper
from .errors.list_tests_error import ListTestsErrorBody, list_tests_error_mapper
from .errors.list_unique_problems_error import ListUniqueProblemsErrorBody, list_unique_problems_error_mapper
from .errors.list_uploads_error import ListUploadsErrorBody, list_uploads_error_mapper
from .errors.list_vpce_configurations_error import (
    ListVpceConfigurationsErrorBody,
    list_vpce_configurations_error_mapper,
)
from .errors.purchase_offering_error import PurchaseOfferingErrorBody, purchase_offering_error_mapper
from .errors.renew_offering_error import RenewOfferingErrorBody, renew_offering_error_mapper
from .errors.schedule_run_error import ScheduleRunErrorBody, schedule_run_error_mapper
from .errors.stop_job_error import StopJobErrorBody, stop_job_error_mapper
from .errors.stop_remote_access_session_error import (
    StopRemoteAccessSessionErrorBody,
    stop_remote_access_session_error_mapper,
)
from .errors.stop_run_error import StopRunErrorBody, stop_run_error_mapper
from .errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from .errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from .errors.update_device_instance_error import UpdateDeviceInstanceErrorBody, update_device_instance_error_mapper
from .errors.update_device_pool_error import UpdateDevicePoolErrorBody, update_device_pool_error_mapper
from .errors.update_instance_profile_error import UpdateInstanceProfileErrorBody, update_instance_profile_error_mapper
from .errors.update_network_profile_error import UpdateNetworkProfileErrorBody, update_network_profile_error_mapper
from .errors.update_project_error import UpdateProjectErrorBody, update_project_error_mapper
from .errors.update_test_grid_project_error import UpdateTestGridProjectErrorBody, update_test_grid_project_error_mapper
from .errors.update_upload_error import UpdateUploadErrorBody, update_upload_error_mapper
from .errors.update_vpce_configuration_error import (
    UpdateVpceConfigurationErrorBody,
    update_vpce_configuration_error_mapper,
)
from .models.enums.x_amz_target import XAmzTargetOrStr
from .models.enums.x_amz_target_create_instance_profile import XAmzTargetCreateInstanceProfileOrStr
from .models.enums.x_amz_target_create_network_profile import XAmzTargetCreateNetworkProfileOrStr
from .models.enums.x_amz_target_create_project import XAmzTargetCreateProjectOrStr
from .models.enums.x_amz_target_create_remote_access_session import XAmzTargetCreateRemoteAccessSessionOrStr
from .models.enums.x_amz_target_create_test_grid_project import XAmzTargetCreateTestGridProjectOrStr
from .models.enums.x_amz_target_create_test_grid_url import XAmzTargetCreateTestGridUrlOrStr
from .models.enums.x_amz_target_create_upload import XAmzTargetCreateUploadOrStr
from .models.enums.x_amz_target_create_vpce_configuration import XAmzTargetCreateVpceConfigurationOrStr
from .models.enums.x_amz_target_delete_device_pool import XAmzTargetDeleteDevicePoolOrStr
from .models.enums.x_amz_target_delete_instance_profile import XAmzTargetDeleteInstanceProfileOrStr
from .models.enums.x_amz_target_delete_network_profile import XAmzTargetDeleteNetworkProfileOrStr
from .models.enums.x_amz_target_delete_project import XAmzTargetDeleteProjectOrStr
from .models.enums.x_amz_target_delete_remote_access_session import XAmzTargetDeleteRemoteAccessSessionOrStr
from .models.enums.x_amz_target_delete_run import XAmzTargetDeleteRunOrStr
from .models.enums.x_amz_target_delete_test_grid_project import XAmzTargetDeleteTestGridProjectOrStr
from .models.enums.x_amz_target_delete_upload import XAmzTargetDeleteUploadOrStr
from .models.enums.x_amz_target_delete_vpce_configuration import XAmzTargetDeleteVpceConfigurationOrStr
from .models.enums.x_amz_target_get_account_settings import XAmzTargetGetAccountSettingsOrStr
from .models.enums.x_amz_target_get_device import XAmzTargetGetDeviceOrStr
from .models.enums.x_amz_target_get_device_instance import XAmzTargetGetDeviceInstanceOrStr
from .models.enums.x_amz_target_get_device_pool import XAmzTargetGetDevicePoolOrStr
from .models.enums.x_amz_target_get_device_pool_compatibility import XAmzTargetGetDevicePoolCompatibilityOrStr
from .models.enums.x_amz_target_get_instance_profile import XAmzTargetGetInstanceProfileOrStr
from .models.enums.x_amz_target_get_job import XAmzTargetGetJobOrStr
from .models.enums.x_amz_target_get_network_profile import XAmzTargetGetNetworkProfileOrStr
from .models.enums.x_amz_target_get_offering_status import XAmzTargetGetOfferingStatusOrStr
from .models.enums.x_amz_target_get_project import XAmzTargetGetProjectOrStr
from .models.enums.x_amz_target_get_remote_access_session import XAmzTargetGetRemoteAccessSessionOrStr
from .models.enums.x_amz_target_get_run import XAmzTargetGetRunOrStr
from .models.enums.x_amz_target_get_suite import XAmzTargetGetSuiteOrStr
from .models.enums.x_amz_target_get_test import XAmzTargetGetTestOrStr
from .models.enums.x_amz_target_get_test_grid_project import XAmzTargetGetTestGridProjectOrStr
from .models.enums.x_amz_target_get_test_grid_session import XAmzTargetGetTestGridSessionOrStr
from .models.enums.x_amz_target_get_upload import XAmzTargetGetUploadOrStr
from .models.enums.x_amz_target_get_vpce_configuration import XAmzTargetGetVpceConfigurationOrStr
from .models.enums.x_amz_target_install_to_remote_access_session import XAmzTargetInstallToRemoteAccessSessionOrStr
from .models.enums.x_amz_target_list_artifacts import XAmzTargetListArtifactsOrStr
from .models.enums.x_amz_target_list_device_instances import XAmzTargetListDeviceInstancesOrStr
from .models.enums.x_amz_target_list_device_pools import XAmzTargetListDevicePoolsOrStr
from .models.enums.x_amz_target_list_devices import XAmzTargetListDevicesOrStr
from .models.enums.x_amz_target_list_instance_profiles import XAmzTargetListInstanceProfilesOrStr
from .models.enums.x_amz_target_list_jobs import XAmzTargetListJobsOrStr
from .models.enums.x_amz_target_list_network_profiles import XAmzTargetListNetworkProfilesOrStr
from .models.enums.x_amz_target_list_offering_promotions import XAmzTargetListOfferingPromotionsOrStr
from .models.enums.x_amz_target_list_offering_transactions import XAmzTargetListOfferingTransactionsOrStr
from .models.enums.x_amz_target_list_offerings import XAmzTargetListOfferingsOrStr
from .models.enums.x_amz_target_list_projects import XAmzTargetListProjectsOrStr
from .models.enums.x_amz_target_list_remote_access_sessions import XAmzTargetListRemoteAccessSessionsOrStr
from .models.enums.x_amz_target_list_runs import XAmzTargetListRunsOrStr
from .models.enums.x_amz_target_list_samples import XAmzTargetListSamplesOrStr
from .models.enums.x_amz_target_list_suites import XAmzTargetListSuitesOrStr
from .models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from .models.enums.x_amz_target_list_test_grid_projects import XAmzTargetListTestGridProjectsOrStr
from .models.enums.x_amz_target_list_test_grid_session_actions import XAmzTargetListTestGridSessionActionsOrStr
from .models.enums.x_amz_target_list_test_grid_session_artifacts import XAmzTargetListTestGridSessionArtifactsOrStr
from .models.enums.x_amz_target_list_test_grid_sessions import XAmzTargetListTestGridSessionsOrStr
from .models.enums.x_amz_target_list_tests import XAmzTargetListTestsOrStr
from .models.enums.x_amz_target_list_unique_problems import XAmzTargetListUniqueProblemsOrStr
from .models.enums.x_amz_target_list_uploads import XAmzTargetListUploadsOrStr
from .models.enums.x_amz_target_list_vpce_configurations import XAmzTargetListVpceConfigurationsOrStr
from .models.enums.x_amz_target_purchase_offering import XAmzTargetPurchaseOfferingOrStr
from .models.enums.x_amz_target_renew_offering import XAmzTargetRenewOfferingOrStr
from .models.enums.x_amz_target_schedule_run import XAmzTargetScheduleRunOrStr
from .models.enums.x_amz_target_stop_job import XAmzTargetStopJobOrStr
from .models.enums.x_amz_target_stop_remote_access_session import XAmzTargetStopRemoteAccessSessionOrStr
from .models.enums.x_amz_target_stop_run import XAmzTargetStopRunOrStr
from .models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from .models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from .models.enums.x_amz_target_update_device_instance import XAmzTargetUpdateDeviceInstanceOrStr
from .models.enums.x_amz_target_update_device_pool import XAmzTargetUpdateDevicePoolOrStr
from .models.enums.x_amz_target_update_instance_profile import XAmzTargetUpdateInstanceProfileOrStr
from .models.enums.x_amz_target_update_network_profile import XAmzTargetUpdateNetworkProfileOrStr
from .models.enums.x_amz_target_update_project import XAmzTargetUpdateProjectOrStr
from .models.enums.x_amz_target_update_test_grid_project import XAmzTargetUpdateTestGridProjectOrStr
from .models.enums.x_amz_target_update_upload import XAmzTargetUpdateUploadOrStr
from .models.enums.x_amz_target_update_vpce_configuration import XAmzTargetUpdateVpceConfigurationOrStr
from .server.server import Server


class AsyncAwsDeviceFarmAwsDeviceFarmApiClient(BaseAwsDeviceFarmAwsDeviceFarmApiClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AwsDeviceFarmAwsDeviceFarmApiClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AWS_DEVICE_FARM_AWS_DEVICE_FARM_API_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def with_raw_response(self) -> AsyncApiWithRawResponse:
        return AsyncApiWithRawResponse(self._raw_client, self._server, self._auth)

    async def create_device_pool(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a device pool.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.create_device_pool(x_amz_target, request_options=request_options))

    async def create_instance_profile(
        self,
        x_amz_target: XAmzTargetCreateInstanceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a profile that can be applied to one or more private fleet device instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.create_instance_profile(x_amz_target, request_options=request_options)
        )

    async def create_network_profile(
        self,
        x_amz_target: XAmzTargetCreateNetworkProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a network profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.create_network_profile(x_amz_target, request_options=request_options)
        )

    async def create_project(
        self, x_amz_target: XAmzTargetCreateProjectOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a project.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException;
                TagOperationException ``error`` is ``RawError``."""
        return unwrap(await self.with_raw_response.create_project(x_amz_target, request_options=request_options))

    async def create_remote_access_session(
        self,
        x_amz_target: XAmzTargetCreateRemoteAccessSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Specifies and starts a remote access session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.create_remote_access_session(x_amz_target, request_options=request_options)
        )

    async def create_test_grid_project(
        self,
        x_amz_target: XAmzTargetCreateTestGridProjectOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Selenium testing project. Projects are used to track TestGridSession instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self.with_raw_response.create_test_grid_project(x_amz_target, request_options=request_options)
        )

    async def create_test_grid_url(
        self,
        x_amz_target: XAmzTargetCreateTestGridUrlOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a signed, short-term URL that can be passed to a Selenium RemoteWebDriver constructor.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; NotFoundException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(await self.with_raw_response.create_test_grid_url(x_amz_target, request_options=request_options))

    async def create_upload(
        self, x_amz_target: XAmzTargetCreateUploadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Uploads an app or test scripts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.create_upload(x_amz_target, request_options=request_options))

    async def create_vpce_configuration(
        self,
        x_amz_target: XAmzTargetCreateVpceConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a configuration record in Device Farm for your Amazon Virtual Private Cloud (VPC) endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; ServiceAccountException ``error`` is ``RawError``."""
        return unwrap(
            await self.with_raw_response.create_vpce_configuration(x_amz_target, request_options=request_options)
        )

    async def delete_device_pool(
        self, x_amz_target: XAmzTargetDeleteDevicePoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a device pool given the pool ARN. Does not allow deletion of curated pools owned by the system.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.delete_device_pool(x_amz_target, request_options=request_options))

    async def delete_instance_profile(
        self,
        x_amz_target: XAmzTargetDeleteInstanceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a profile that can be applied to one or more private device instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.delete_instance_profile(x_amz_target, request_options=request_options)
        )

    async def delete_network_profile(
        self,
        x_amz_target: XAmzTargetDeleteNetworkProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a network profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.delete_network_profile(x_amz_target, request_options=request_options)
        )

    async def delete_project(
        self, x_amz_target: XAmzTargetDeleteProjectOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an AWS Device Farm project, given the project ARN. You cannot delete a project if it has an active
        run or session. You cannot undo this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.delete_project(x_amz_target, request_options=request_options))

    async def delete_remote_access_session(
        self,
        x_amz_target: XAmzTargetDeleteRemoteAccessSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a completed remote access session and its results. You cannot delete a remote access session if it is
        still active. You cannot undo this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.delete_remote_access_session(x_amz_target, request_options=request_options)
        )

    async def delete_run(
        self, x_amz_target: XAmzTargetDeleteRunOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the run, given the run ARN. You cannot delete a run if it is still active. You cannot undo this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.delete_run(x_amz_target, request_options=request_options))

    async def delete_test_grid_project(
        self,
        x_amz_target: XAmzTargetDeleteTestGridProjectOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a Selenium testing project and all content generated under it. You cannot delete a project if it has
        active sessions. You cannot undo this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; NotFoundException CannotDeleteException InternalServiceException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.delete_test_grid_project(x_amz_target, request_options=request_options)
        )

    async def delete_upload(
        self, x_amz_target: XAmzTargetDeleteUploadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an upload given the upload ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.delete_upload(x_amz_target, request_options=request_options))

    async def delete_vpce_configuration(
        self,
        x_amz_target: XAmzTargetDeleteVpceConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a configuration for your Amazon Virtual Private Cloud (VPC) endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; InvalidOperationException; NotFoundException; ServiceAccountException ``error``
                is ``RawError``."""
        return unwrap(
            await self.with_raw_response.delete_vpce_configuration(x_amz_target, request_options=request_options)
        )

    async def get_account_settings(
        self,
        x_amz_target: XAmzTargetGetAccountSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the number of unmetered iOS or unmetered Android devices that have been purchased by the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.get_account_settings(x_amz_target, request_options=request_options))

    async def get_device(
        self, x_amz_target: XAmzTargetGetDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a unique device type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.get_device(x_amz_target, request_options=request_options))

    async def get_device_instance(
        self,
        x_amz_target: XAmzTargetGetDeviceInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a device instance that belongs to a private device fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.get_device_instance(x_amz_target, request_options=request_options))

    async def get_device_pool(
        self, x_amz_target: XAmzTargetGetDevicePoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a device pool.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.get_device_pool(x_amz_target, request_options=request_options))

    async def get_device_pool_compatibility(
        self,
        x_amz_target: XAmzTargetGetDevicePoolCompatibilityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about compatibility with a device pool.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.get_device_pool_compatibility(x_amz_target, request_options=request_options)
        )

    async def get_instance_profile(
        self,
        x_amz_target: XAmzTargetGetInstanceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the specified instance profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.get_instance_profile(x_amz_target, request_options=request_options))

    async def get_job(
        self, x_amz_target: XAmzTargetGetJobOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.get_job(x_amz_target, request_options=request_options))

    async def get_network_profile(
        self,
        x_amz_target: XAmzTargetGetNetworkProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a network profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.get_network_profile(x_amz_target, request_options=request_options))

    async def get_offering_status(
        self,
        x_amz_target: XAmzTargetGetOfferingStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the current status and future status of all offerings purchased by an AWS account. The response
        indicates how many offerings are currently available and the offerings that will be available in the next
        period. The API returns a NotEligible error if the user is not permitted to invoke the operation. If you must be
        able to invoke this operation, contact aws-devicefarm-support@amazon.com.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotEligibleException; NotFoundException;
                ServiceAccountException ``error`` is ``RawError``."""
        return unwrap(await self.with_raw_response.get_offering_status(x_amz_target, request_options=request_options))

    async def get_project(
        self, x_amz_target: XAmzTargetGetProjectOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a project.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.get_project(x_amz_target, request_options=request_options))

    async def get_remote_access_session(
        self,
        x_amz_target: XAmzTargetGetRemoteAccessSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a link to a currently running remote access session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.get_remote_access_session(x_amz_target, request_options=request_options)
        )

    async def get_run(
        self, x_amz_target: XAmzTargetGetRunOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.get_run(x_amz_target, request_options=request_options))

    async def get_suite(
        self, x_amz_target: XAmzTargetGetSuiteOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a suite.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.get_suite(x_amz_target, request_options=request_options))

    async def get_test(
        self, x_amz_target: XAmzTargetGetTestOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a test.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.get_test(x_amz_target, request_options=request_options))

    async def get_test_grid_project(
        self,
        x_amz_target: XAmzTargetGetTestGridProjectOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about a Selenium testing project.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; NotFoundException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(await self.with_raw_response.get_test_grid_project(x_amz_target, request_options=request_options))

    async def get_test_grid_session(
        self,
        x_amz_target: XAmzTargetGetTestGridSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """A session is an instance of a browser created through a RemoteWebDriver with the URL from
        CreateTestGridUrlResult. You can use the following to look up sessions: The session ARN. The project ARN and a
        session ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; NotFoundException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(await self.with_raw_response.get_test_grid_session(x_amz_target, request_options=request_options))

    async def get_upload(
        self, x_amz_target: XAmzTargetGetUploadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about an upload.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.get_upload(x_amz_target, request_options=request_options))

    async def get_vpce_configuration(
        self,
        x_amz_target: XAmzTargetGetVpceConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the configuration settings for your Amazon Virtual Private Cloud (VPC) endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; NotFoundException; ServiceAccountException ``error`` is ``RawError``."""
        return unwrap(
            await self.with_raw_response.get_vpce_configuration(x_amz_target, request_options=request_options)
        )

    async def install_to_remote_access_session(
        self,
        x_amz_target: XAmzTargetInstallToRemoteAccessSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Installs an application to the device in a remote access session. For Android applications, the file must be
        in .apk format. For iOS applications, the file must be in .ipa format.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.install_to_remote_access_session(x_amz_target, request_options=request_options)
        )

    async def list_artifacts(
        self, x_amz_target: XAmzTargetListArtifactsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about artifacts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_artifacts(x_amz_target, request_options=request_options))

    async def list_device_instances(
        self,
        x_amz_target: XAmzTargetListDeviceInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the private device instances associated with one or more AWS accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_device_instances(x_amz_target, request_options=request_options))

    async def list_device_pools(
        self, x_amz_target: XAmzTargetListDevicePoolsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about device pools.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_device_pools(x_amz_target, request_options=request_options))

    async def list_devices(
        self, x_amz_target: XAmzTargetListDevicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about unique device types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_devices(x_amz_target, request_options=request_options))

    async def list_instance_profiles(
        self,
        x_amz_target: XAmzTargetListInstanceProfilesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about all the instance profiles in an AWS account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.list_instance_profiles(x_amz_target, request_options=request_options)
        )

    async def list_jobs(
        self, x_amz_target: XAmzTargetListJobsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about jobs for a given test run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_jobs(x_amz_target, request_options=request_options))

    async def list_network_profiles(
        self,
        x_amz_target: XAmzTargetListNetworkProfilesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the list of available network profiles.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_network_profiles(x_amz_target, request_options=request_options))

    async def list_offering_promotions(
        self,
        x_amz_target: XAmzTargetListOfferingPromotionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of offering promotions. Each offering promotion record contains the ID and description of the
        promotion. The API returns a NotEligible error if the caller is not permitted to invoke the operation. Contact
        aws-devicefarm-support@amazon.com if you must be able to invoke this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotEligibleException; NotFoundException;
                ServiceAccountException ``error`` is ``RawError``."""
        return unwrap(
            await self.with_raw_response.list_offering_promotions(x_amz_target, request_options=request_options)
        )

    async def list_offering_transactions(
        self,
        x_amz_target: XAmzTargetListOfferingTransactionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all historical purchases, renewals, and system renewal transactions for an AWS account. The
        list is paginated and ordered by a descending timestamp (most recent transactions are first). The API returns a
        NotEligible error if the user is not permitted to invoke the operation. If you must be able to invoke this
        operation, contact aws-devicefarm-support@amazon.com.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotEligibleException; NotFoundException;
                ServiceAccountException ``error`` is ``RawError``."""
        return unwrap(
            await self.with_raw_response.list_offering_transactions(x_amz_target, request_options=request_options)
        )

    async def list_offerings(
        self, x_amz_target: XAmzTargetListOfferingsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of products or offerings that the user can manage through the API. Each offering record
        indicates the recurring price per unit and the frequency for that offering. The API returns a NotEligible error
        if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact
        aws-devicefarm-support@amazon.com.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotEligibleException; NotFoundException;
                ServiceAccountException ``error`` is ``RawError``."""
        return unwrap(await self.with_raw_response.list_offerings(x_amz_target, request_options=request_options))

    async def list_projects(
        self, x_amz_target: XAmzTargetListProjectsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about projects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_projects(x_amz_target, request_options=request_options))

    async def list_remote_access_sessions(
        self,
        x_amz_target: XAmzTargetListRemoteAccessSessionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all currently running remote access sessions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.list_remote_access_sessions(x_amz_target, request_options=request_options)
        )

    async def list_runs(
        self, x_amz_target: XAmzTargetListRunsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about runs, given an AWS Device Farm project ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_runs(x_amz_target, request_options=request_options))

    async def list_samples(
        self, x_amz_target: XAmzTargetListSamplesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about samples, given an AWS Device Farm job ARN. Device Farm does not support performance
        data samples during test executions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_samples(x_amz_target, request_options=request_options))

    async def list_suites(
        self, x_amz_target: XAmzTargetListSuitesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about test suites for a given job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_suites(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """List the tags for an AWS Device Farm resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; NotFoundException; TagOperationException ``error`` is ``RawError``."""
        return unwrap(
            await self.with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def list_test_grid_projects(
        self,
        x_amz_target: XAmzTargetListTestGridProjectsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a list of all Selenium testing projects in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self.with_raw_response.list_test_grid_projects(x_amz_target, request_options=request_options)
        )

    async def list_test_grid_session_actions(
        self,
        x_amz_target: XAmzTargetListTestGridSessionActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of the actions taken in a TestGridSession.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; NotFoundException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self.with_raw_response.list_test_grid_session_actions(x_amz_target, request_options=request_options)
        )

    async def list_test_grid_session_artifacts(
        self,
        x_amz_target: XAmzTargetListTestGridSessionArtifactsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of artifacts created during the session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; NotFoundException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self.with_raw_response.list_test_grid_session_artifacts(x_amz_target, request_options=request_options)
        )

    async def list_test_grid_sessions(
        self,
        x_amz_target: XAmzTargetListTestGridSessionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of sessions for a TestGridProject.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; NotFoundException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self.with_raw_response.list_test_grid_sessions(x_amz_target, request_options=request_options)
        )

    async def list_tests(
        self, x_amz_target: XAmzTargetListTestsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about tests in a given test suite.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_tests(x_amz_target, request_options=request_options))

    async def list_unique_problems(
        self,
        x_amz_target: XAmzTargetListUniqueProblemsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about unique problems, such as exceptions or crashes. Unique problems are defined as a
        single instance of an error across a run, job, or suite. For example, if a call in your application consistently
        raises an exception (OutOfBoundsException in MyActivity.java:386), ListUniqueProblems returns a single entry
        instead of many individual entries for that exception.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_unique_problems(x_amz_target, request_options=request_options))

    async def list_uploads(
        self, x_amz_target: XAmzTargetListUploadsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about uploads, given an AWS Device Farm project ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.list_uploads(x_amz_target, request_options=request_options))

    async def list_vpce_configurations(
        self,
        x_amz_target: XAmzTargetListVpceConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about all Amazon Virtual Private Cloud (VPC) endpoint configurations in the AWS account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; ServiceAccountException ``error`` is ``RawError``."""
        return unwrap(
            await self.with_raw_response.list_vpce_configurations(x_amz_target, request_options=request_options)
        )

    async def purchase_offering(
        self, x_amz_target: XAmzTargetPurchaseOfferingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Immediately purchases offerings for an AWS account. Offerings renew with the latest total purchased quantity
        for an offering, unless the renewal was overridden. The API returns a NotEligible error if the user is not
        permitted to invoke the operation. If you must be able to invoke this operation, contact
        aws-devicefarm-support@amazon.com.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotEligibleException; NotFoundException;
                ServiceAccountException ``error`` is ``RawError``."""
        return unwrap(await self.with_raw_response.purchase_offering(x_amz_target, request_options=request_options))

    async def renew_offering(
        self, x_amz_target: XAmzTargetRenewOfferingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Explicitly sets the quantity of devices to renew for an offering, starting from the effectiveDate of the next
        period. The API returns a NotEligible error if the user is not permitted to invoke the operation. If you must be
        able to invoke this operation, contact aws-devicefarm-support@amazon.com.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotEligibleException; NotFoundException;
                ServiceAccountException ``error`` is ``RawError``."""
        return unwrap(await self.with_raw_response.renew_offering(x_amz_target, request_options=request_options))

    async def schedule_run(
        self, x_amz_target: XAmzTargetScheduleRunOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Schedules a run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; IdempotencyException; LimitExceededException; NotFoundException;
                ServiceAccountException ``error`` is ``RawError``."""
        return unwrap(await self.with_raw_response.schedule_run(x_amz_target, request_options=request_options))

    async def stop_job(
        self, x_amz_target: XAmzTargetStopJobOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Initiates a stop request for the current job. AWS Device Farm immediately stops the job on the device where
        tests have not started. You are not billed for this device. On the device where tests have started, setup suite
        and teardown suite tests run to completion on the device. You are billed for setup, teardown, and any tests that
        were in progress or already completed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.stop_job(x_amz_target, request_options=request_options))

    async def stop_remote_access_session(
        self,
        x_amz_target: XAmzTargetStopRemoteAccessSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Ends a specified remote access session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.stop_remote_access_session(x_amz_target, request_options=request_options)
        )

    async def stop_run(
        self, x_amz_target: XAmzTargetStopRunOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Initiates a stop request for the current test run. AWS Device Farm immediately stops the run on devices where
        tests have not started. You are not billed for these devices. On devices where tests have started executing,
        setup suite and teardown suite tests run to completion on those devices. You are billed for setup, teardown, and
        any tests that were in progress or already completed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.stop_run(x_amz_target, request_options=request_options))

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed. When a resource is deleted, the tags
        associated with that resource are also deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; NotFoundException; TagOperationException; TagPolicyException;
                TooManyTagsException ``error`` is ``RawError``."""
        return unwrap(await self.with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; NotFoundException; TagOperationException ``error`` is ``RawError``."""
        return unwrap(await self.with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_device_instance(
        self,
        x_amz_target: XAmzTargetUpdateDeviceInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates information about a private device instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.update_device_instance(x_amz_target, request_options=request_options)
        )

    async def update_device_pool(
        self, x_amz_target: XAmzTargetUpdateDevicePoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the name, description, and rules in a device pool given the attributes and the pool ARN. Rule
        updates are all-or-nothing, meaning they can only be updated as a whole (or not at all).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.update_device_pool(x_amz_target, request_options=request_options))

    async def update_instance_profile(
        self,
        x_amz_target: XAmzTargetUpdateInstanceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates information about an existing private device instance profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.update_instance_profile(x_amz_target, request_options=request_options)
        )

    async def update_network_profile(
        self,
        x_amz_target: XAmzTargetUpdateNetworkProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the network profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.update_network_profile(x_amz_target, request_options=request_options)
        )

    async def update_project(
        self, x_amz_target: XAmzTargetUpdateProjectOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the specified project name, given the project ARN and a new name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.update_project(x_amz_target, request_options=request_options))

    async def update_test_grid_project(
        self,
        x_amz_target: XAmzTargetUpdateTestGridProjectOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Change details of a project.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException InternalServiceException ``error`` is
                ``RawError``."""
        return unwrap(
            await self.with_raw_response.update_test_grid_project(x_amz_target, request_options=request_options)
        )

    async def update_upload(
        self, x_amz_target: XAmzTargetUpdateUploadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates an uploaded test spec.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; LimitExceededException; NotFoundException; ServiceAccountException ``error`` is
                ``RawError``."""
        return unwrap(await self.with_raw_response.update_upload(x_amz_target, request_options=request_options))

    async def update_vpce_configuration(
        self,
        x_amz_target: XAmzTargetUpdateVpceConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates information about an Amazon Virtual Private Cloud (VPC) endpoint configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArgumentException; InvalidOperationException; NotFoundException; ServiceAccountException ``error``
                is ``RawError``."""
        return unwrap(
            await self.with_raw_response.update_vpce_configuration(x_amz_target, request_options=request_options)
        )

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


class AsyncApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_device_pool(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDevicePoolErrorBody]:
        """Creates a device pool.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDevicePool"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_device_pool_error_mapper,
            request_options=request_options,
        )

    async def create_instance_profile(
        self,
        x_amz_target: XAmzTargetCreateInstanceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstanceProfileErrorBody]:
        """Creates a profile that can be applied to one or more private fleet device instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstanceProfile"),
            headers=[
                param[XAmzTargetCreateInstanceProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_instance_profile_error_mapper,
            request_options=request_options,
        )

    async def create_network_profile(
        self,
        x_amz_target: XAmzTargetCreateNetworkProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateNetworkProfileErrorBody]:
        """Creates a network profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateNetworkProfile"),
            headers=[
                param[XAmzTargetCreateNetworkProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_network_profile_error_mapper,
            request_options=request_options,
        )

    async def create_project(
        self, x_amz_target: XAmzTargetCreateProjectOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateProjectErrorBody]:
        """Creates a project.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateProject"),
            headers=[
                param[XAmzTargetCreateProjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_project_error_mapper,
            request_options=request_options,
        )

    async def create_remote_access_session(
        self,
        x_amz_target: XAmzTargetCreateRemoteAccessSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRemoteAccessSessionErrorBody]:
        """Specifies and starts a remote access session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRemoteAccessSession"),
            headers=[
                param[XAmzTargetCreateRemoteAccessSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_remote_access_session_error_mapper,
            request_options=request_options,
        )

    async def create_test_grid_project(
        self,
        x_amz_target: XAmzTargetCreateTestGridProjectOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTestGridProjectErrorBody]:
        """Creates a Selenium testing project. Projects are used to track TestGridSession instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTestGridProject"),
            headers=[
                param[XAmzTargetCreateTestGridProjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_test_grid_project_error_mapper,
            request_options=request_options,
        )

    async def create_test_grid_url(
        self,
        x_amz_target: XAmzTargetCreateTestGridUrlOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTestGridUrlErrorBody]:
        """Creates a signed, short-term URL that can be passed to a Selenium RemoteWebDriver constructor.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTestGridUrl"),
            headers=[
                param[XAmzTargetCreateTestGridUrlOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_test_grid_url_error_mapper,
            request_options=request_options,
        )

    async def create_upload(
        self, x_amz_target: XAmzTargetCreateUploadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateUploadErrorBody]:
        """Uploads an app or test scripts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateUpload"),
            headers=[
                param[XAmzTargetCreateUploadOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_upload_error_mapper,
            request_options=request_options,
        )

    async def create_vpce_configuration(
        self,
        x_amz_target: XAmzTargetCreateVpceConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateVpceConfigurationErrorBody]:
        """Creates a configuration record in Device Farm for your Amazon Virtual Private Cloud (VPC) endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateVPCEConfiguration"),
            headers=[
                param[XAmzTargetCreateVpceConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_vpce_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_device_pool(
        self, x_amz_target: XAmzTargetDeleteDevicePoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDevicePoolErrorBody]:
        """Deletes a device pool given the pool ARN. Does not allow deletion of curated pools owned by the system.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDevicePool"),
            headers=[
                param[XAmzTargetDeleteDevicePoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_device_pool_error_mapper,
            request_options=request_options,
        )

    async def delete_instance_profile(
        self,
        x_amz_target: XAmzTargetDeleteInstanceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInstanceProfileErrorBody]:
        """Deletes a profile that can be applied to one or more private device instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInstanceProfile"),
            headers=[
                param[XAmzTargetDeleteInstanceProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_instance_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_network_profile(
        self,
        x_amz_target: XAmzTargetDeleteNetworkProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteNetworkProfileErrorBody]:
        """Deletes a network profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteNetworkProfile"),
            headers=[
                param[XAmzTargetDeleteNetworkProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_network_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_project(
        self, x_amz_target: XAmzTargetDeleteProjectOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteProjectErrorBody]:
        """Deletes an AWS Device Farm project, given the project ARN. You cannot delete a project if it has an active
        run or session. You cannot undo this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProject"),
            headers=[
                param[XAmzTargetDeleteProjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_project_error_mapper,
            request_options=request_options,
        )

    async def delete_remote_access_session(
        self,
        x_amz_target: XAmzTargetDeleteRemoteAccessSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRemoteAccessSessionErrorBody]:
        """Deletes a completed remote access session and its results. You cannot delete a remote access session if it is
        still active. You cannot undo this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRemoteAccessSession"),
            headers=[
                param[XAmzTargetDeleteRemoteAccessSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_remote_access_session_error_mapper,
            request_options=request_options,
        )

    async def delete_run(
        self, x_amz_target: XAmzTargetDeleteRunOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRunErrorBody]:
        """Deletes the run, given the run ARN. You cannot delete a run if it is still active. You cannot undo this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRun"),
            headers=[
                param[XAmzTargetDeleteRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_run_error_mapper,
            request_options=request_options,
        )

    async def delete_test_grid_project(
        self,
        x_amz_target: XAmzTargetDeleteTestGridProjectOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTestGridProjectErrorBody]:
        """Deletes a Selenium testing project and all content generated under it. You cannot delete a project if it has
        active sessions. You cannot undo this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTestGridProject"),
            headers=[
                param[XAmzTargetDeleteTestGridProjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_test_grid_project_error_mapper,
            request_options=request_options,
        )

    async def delete_upload(
        self, x_amz_target: XAmzTargetDeleteUploadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUploadErrorBody]:
        """Deletes an upload given the upload ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteUpload"),
            headers=[
                param[XAmzTargetDeleteUploadOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_upload_error_mapper,
            request_options=request_options,
        )

    async def delete_vpce_configuration(
        self,
        x_amz_target: XAmzTargetDeleteVpceConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteVpceConfigurationErrorBody]:
        """Deletes a configuration for your Amazon Virtual Private Cloud (VPC) endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteVPCEConfiguration"),
            headers=[
                param[XAmzTargetDeleteVpceConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_vpce_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_account_settings(
        self,
        x_amz_target: XAmzTargetGetAccountSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountSettingsErrorBody]:
        """Returns the number of unmetered iOS or unmetered Android devices that have been purchased by the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAccountSettings"),
            headers=[
                param[XAmzTargetGetAccountSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_account_settings_error_mapper,
            request_options=request_options,
        )

    async def get_device(
        self, x_amz_target: XAmzTargetGetDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeviceErrorBody]:
        """Gets information about a unique device type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDevice"),
            headers=[
                param[XAmzTargetGetDeviceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_device_error_mapper,
            request_options=request_options,
        )

    async def get_device_instance(
        self,
        x_amz_target: XAmzTargetGetDeviceInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDeviceInstanceErrorBody]:
        """Returns information about a device instance that belongs to a private device fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeviceInstance"),
            headers=[
                param[XAmzTargetGetDeviceInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_device_instance_error_mapper,
            request_options=request_options,
        )

    async def get_device_pool(
        self, x_amz_target: XAmzTargetGetDevicePoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDevicePoolErrorBody]:
        """Gets information about a device pool.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDevicePool"),
            headers=[
                param[XAmzTargetGetDevicePoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_device_pool_error_mapper,
            request_options=request_options,
        )

    async def get_device_pool_compatibility(
        self,
        x_amz_target: XAmzTargetGetDevicePoolCompatibilityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDevicePoolCompatibilityErrorBody]:
        """Gets information about compatibility with a device pool.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDevicePoolCompatibility"),
            headers=[
                param[XAmzTargetGetDevicePoolCompatibilityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_device_pool_compatibility_error_mapper,
            request_options=request_options,
        )

    async def get_instance_profile(
        self,
        x_amz_target: XAmzTargetGetInstanceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInstanceProfileErrorBody]:
        """Returns information about the specified instance profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstanceProfile"),
            headers=[
                param[XAmzTargetGetInstanceProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_instance_profile_error_mapper,
            request_options=request_options,
        )

    async def get_job(
        self, x_amz_target: XAmzTargetGetJobOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetJobErrorBody]:
        """Gets information about a job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetJob"),
            headers=[
                param[XAmzTargetGetJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_job_error_mapper,
            request_options=request_options,
        )

    async def get_network_profile(
        self,
        x_amz_target: XAmzTargetGetNetworkProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetNetworkProfileErrorBody]:
        """Returns information about a network profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetNetworkProfile"),
            headers=[
                param[XAmzTargetGetNetworkProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_network_profile_error_mapper,
            request_options=request_options,
        )

    async def get_offering_status(
        self,
        x_amz_target: XAmzTargetGetOfferingStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOfferingStatusErrorBody]:
        """Gets the current status and future status of all offerings purchased by an AWS account. The response
        indicates how many offerings are currently available and the offerings that will be available in the next
        period. The API returns a NotEligible error if the user is not permitted to invoke the operation. If you must be
        able to invoke this operation, contact aws-devicefarm-support@amazon.com.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOfferingStatus"),
            headers=[
                param[XAmzTargetGetOfferingStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_offering_status_error_mapper,
            request_options=request_options,
        )

    async def get_project(
        self, x_amz_target: XAmzTargetGetProjectOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetProjectErrorBody]:
        """Gets information about a project.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetProject"),
            headers=[
                param[XAmzTargetGetProjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_project_error_mapper,
            request_options=request_options,
        )

    async def get_remote_access_session(
        self,
        x_amz_target: XAmzTargetGetRemoteAccessSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRemoteAccessSessionErrorBody]:
        """Returns a link to a currently running remote access session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRemoteAccessSession"),
            headers=[
                param[XAmzTargetGetRemoteAccessSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_remote_access_session_error_mapper,
            request_options=request_options,
        )

    async def get_run(
        self, x_amz_target: XAmzTargetGetRunOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRunErrorBody]:
        """Gets information about a run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRun"),
            headers=[
                param[XAmzTargetGetRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_run_error_mapper,
            request_options=request_options,
        )

    async def get_suite(
        self, x_amz_target: XAmzTargetGetSuiteOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSuiteErrorBody]:
        """Gets information about a suite.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSuite"),
            headers=[
                param[XAmzTargetGetSuiteOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_suite_error_mapper,
            request_options=request_options,
        )

    async def get_test(
        self, x_amz_target: XAmzTargetGetTestOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTestErrorBody]:
        """Gets information about a test.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTest"),
            headers=[
                param[XAmzTargetGetTestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_test_error_mapper,
            request_options=request_options,
        )

    async def get_test_grid_project(
        self,
        x_amz_target: XAmzTargetGetTestGridProjectOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTestGridProjectErrorBody]:
        """Retrieves information about a Selenium testing project.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTestGridProject"),
            headers=[
                param[XAmzTargetGetTestGridProjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_test_grid_project_error_mapper,
            request_options=request_options,
        )

    async def get_test_grid_session(
        self,
        x_amz_target: XAmzTargetGetTestGridSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTestGridSessionErrorBody]:
        """A session is an instance of a browser created through a RemoteWebDriver with the URL from
        CreateTestGridUrlResult. You can use the following to look up sessions: The session ARN. The project ARN and a
        session ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTestGridSession"),
            headers=[
                param[XAmzTargetGetTestGridSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_test_grid_session_error_mapper,
            request_options=request_options,
        )

    async def get_upload(
        self, x_amz_target: XAmzTargetGetUploadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetUploadErrorBody]:
        """Gets information about an upload.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetUpload"),
            headers=[
                param[XAmzTargetGetUploadOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_upload_error_mapper,
            request_options=request_options,
        )

    async def get_vpce_configuration(
        self,
        x_amz_target: XAmzTargetGetVpceConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetVpceConfigurationErrorBody]:
        """Returns information about the configuration settings for your Amazon Virtual Private Cloud (VPC) endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetVPCEConfiguration"),
            headers=[
                param[XAmzTargetGetVpceConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_vpce_configuration_error_mapper,
            request_options=request_options,
        )

    async def install_to_remote_access_session(
        self,
        x_amz_target: XAmzTargetInstallToRemoteAccessSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, InstallToRemoteAccessSessionErrorBody]:
        """Installs an application to the device in a remote access session. For Android applications, the file must be
        in .apk format. For iOS applications, the file must be in .ipa format.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#InstallToRemoteAccessSession"),
            headers=[
                param[XAmzTargetInstallToRemoteAccessSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=install_to_remote_access_session_error_mapper,
            request_options=request_options,
        )

    async def list_artifacts(
        self, x_amz_target: XAmzTargetListArtifactsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListArtifactsErrorBody]:
        """Gets information about artifacts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListArtifacts"),
            headers=[
                param[XAmzTargetListArtifactsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_artifacts_error_mapper,
            request_options=request_options,
        )

    async def list_device_instances(
        self,
        x_amz_target: XAmzTargetListDeviceInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDeviceInstancesErrorBody]:
        """Returns information about the private device instances associated with one or more AWS accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeviceInstances"),
            headers=[
                param[XAmzTargetListDeviceInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_device_instances_error_mapper,
            request_options=request_options,
        )

    async def list_device_pools(
        self, x_amz_target: XAmzTargetListDevicePoolsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDevicePoolsErrorBody]:
        """Gets information about device pools.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDevicePools"),
            headers=[
                param[XAmzTargetListDevicePoolsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_device_pools_error_mapper,
            request_options=request_options,
        )

    async def list_devices(
        self, x_amz_target: XAmzTargetListDevicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDevicesErrorBody]:
        """Gets information about unique device types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDevices"),
            headers=[
                param[XAmzTargetListDevicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_devices_error_mapper,
            request_options=request_options,
        )

    async def list_instance_profiles(
        self,
        x_amz_target: XAmzTargetListInstanceProfilesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListInstanceProfilesErrorBody]:
        """Returns information about all the instance profiles in an AWS account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListInstanceProfiles"),
            headers=[
                param[XAmzTargetListInstanceProfilesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_instance_profiles_error_mapper,
            request_options=request_options,
        )

    async def list_jobs(
        self, x_amz_target: XAmzTargetListJobsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListJobsErrorBody]:
        """Gets information about jobs for a given test run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListJobs"),
            headers=[
                param[XAmzTargetListJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    async def list_network_profiles(
        self,
        x_amz_target: XAmzTargetListNetworkProfilesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListNetworkProfilesErrorBody]:
        """Returns the list of available network profiles.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListNetworkProfiles"),
            headers=[
                param[XAmzTargetListNetworkProfilesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_network_profiles_error_mapper,
            request_options=request_options,
        )

    async def list_offering_promotions(
        self,
        x_amz_target: XAmzTargetListOfferingPromotionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListOfferingPromotionsErrorBody]:
        """Returns a list of offering promotions. Each offering promotion record contains the ID and description of the
        promotion. The API returns a NotEligible error if the caller is not permitted to invoke the operation. Contact
        aws-devicefarm-support@amazon.com if you must be able to invoke this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListOfferingPromotions"),
            headers=[
                param[XAmzTargetListOfferingPromotionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_offering_promotions_error_mapper,
            request_options=request_options,
        )

    async def list_offering_transactions(
        self,
        x_amz_target: XAmzTargetListOfferingTransactionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListOfferingTransactionsErrorBody]:
        """Returns a list of all historical purchases, renewals, and system renewal transactions for an AWS account. The
        list is paginated and ordered by a descending timestamp (most recent transactions are first). The API returns a
        NotEligible error if the user is not permitted to invoke the operation. If you must be able to invoke this
        operation, contact aws-devicefarm-support@amazon.com.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListOfferingTransactions"),
            headers=[
                param[XAmzTargetListOfferingTransactionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_offering_transactions_error_mapper,
            request_options=request_options,
        )

    async def list_offerings(
        self, x_amz_target: XAmzTargetListOfferingsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListOfferingsErrorBody]:
        """Returns a list of products or offerings that the user can manage through the API. Each offering record
        indicates the recurring price per unit and the frequency for that offering. The API returns a NotEligible error
        if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact
        aws-devicefarm-support@amazon.com.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListOfferings"),
            headers=[
                param[XAmzTargetListOfferingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_offerings_error_mapper,
            request_options=request_options,
        )

    async def list_projects(
        self, x_amz_target: XAmzTargetListProjectsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListProjectsErrorBody]:
        """Gets information about projects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListProjects"),
            headers=[
                param[XAmzTargetListProjectsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_projects_error_mapper,
            request_options=request_options,
        )

    async def list_remote_access_sessions(
        self,
        x_amz_target: XAmzTargetListRemoteAccessSessionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRemoteAccessSessionsErrorBody]:
        """Returns a list of all currently running remote access sessions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRemoteAccessSessions"),
            headers=[
                param[XAmzTargetListRemoteAccessSessionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_remote_access_sessions_error_mapper,
            request_options=request_options,
        )

    async def list_runs(
        self, x_amz_target: XAmzTargetListRunsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRunsErrorBody]:
        """Gets information about runs, given an AWS Device Farm project ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRuns"),
            headers=[
                param[XAmzTargetListRunsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_runs_error_mapper,
            request_options=request_options,
        )

    async def list_samples(
        self, x_amz_target: XAmzTargetListSamplesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSamplesErrorBody]:
        """Gets information about samples, given an AWS Device Farm job ARN. Device Farm does not support performance
        data samples during test executions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSamples"),
            headers=[
                param[XAmzTargetListSamplesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_samples_error_mapper,
            request_options=request_options,
        )

    async def list_suites(
        self, x_amz_target: XAmzTargetListSuitesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSuitesErrorBody]:
        """Gets information about test suites for a given job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSuites"),
            headers=[
                param[XAmzTargetListSuitesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_suites_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """List the tags for an AWS Device Farm resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_test_grid_projects(
        self,
        x_amz_target: XAmzTargetListTestGridProjectsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTestGridProjectsErrorBody]:
        """Gets a list of all Selenium testing projects in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTestGridProjects"),
            headers=[
                param[XAmzTargetListTestGridProjectsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_test_grid_projects_error_mapper,
            request_options=request_options,
        )

    async def list_test_grid_session_actions(
        self,
        x_amz_target: XAmzTargetListTestGridSessionActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTestGridSessionActionsErrorBody]:
        """Returns a list of the actions taken in a TestGridSession.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTestGridSessionActions"),
            headers=[
                param[XAmzTargetListTestGridSessionActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_test_grid_session_actions_error_mapper,
            request_options=request_options,
        )

    async def list_test_grid_session_artifacts(
        self,
        x_amz_target: XAmzTargetListTestGridSessionArtifactsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTestGridSessionArtifactsErrorBody]:
        """Retrieves a list of artifacts created during the session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTestGridSessionArtifacts"),
            headers=[
                param[XAmzTargetListTestGridSessionArtifactsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_test_grid_session_artifacts_error_mapper,
            request_options=request_options,
        )

    async def list_test_grid_sessions(
        self,
        x_amz_target: XAmzTargetListTestGridSessionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTestGridSessionsErrorBody]:
        """Retrieves a list of sessions for a TestGridProject.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTestGridSessions"),
            headers=[
                param[XAmzTargetListTestGridSessionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_test_grid_sessions_error_mapper,
            request_options=request_options,
        )

    async def list_tests(
        self, x_amz_target: XAmzTargetListTestsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTestsErrorBody]:
        """Gets information about tests in a given test suite.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTests"),
            headers=[
                param[XAmzTargetListTestsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tests_error_mapper,
            request_options=request_options,
        )

    async def list_unique_problems(
        self,
        x_amz_target: XAmzTargetListUniqueProblemsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUniqueProblemsErrorBody]:
        """Gets information about unique problems, such as exceptions or crashes. Unique problems are defined as a
        single instance of an error across a run, job, or suite. For example, if a call in your application consistently
        raises an exception (OutOfBoundsException in MyActivity.java:386), ListUniqueProblems returns a single entry
        instead of many individual entries for that exception.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListUniqueProblems"),
            headers=[
                param[XAmzTargetListUniqueProblemsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_unique_problems_error_mapper,
            request_options=request_options,
        )

    async def list_uploads(
        self, x_amz_target: XAmzTargetListUploadsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUploadsErrorBody]:
        """Gets information about uploads, given an AWS Device Farm project ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListUploads"),
            headers=[
                param[XAmzTargetListUploadsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_uploads_error_mapper,
            request_options=request_options,
        )

    async def list_vpce_configurations(
        self,
        x_amz_target: XAmzTargetListVpceConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListVpceConfigurationsErrorBody]:
        """Returns information about all Amazon Virtual Private Cloud (VPC) endpoint configurations in the AWS account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListVPCEConfigurations"),
            headers=[
                param[XAmzTargetListVpceConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_vpce_configurations_error_mapper,
            request_options=request_options,
        )

    async def purchase_offering(
        self, x_amz_target: XAmzTargetPurchaseOfferingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PurchaseOfferingErrorBody]:
        """Immediately purchases offerings for an AWS account. Offerings renew with the latest total purchased quantity
        for an offering, unless the renewal was overridden. The API returns a NotEligible error if the user is not
        permitted to invoke the operation. If you must be able to invoke this operation, contact
        aws-devicefarm-support@amazon.com.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PurchaseOffering"),
            headers=[
                param[XAmzTargetPurchaseOfferingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=purchase_offering_error_mapper,
            request_options=request_options,
        )

    async def renew_offering(
        self, x_amz_target: XAmzTargetRenewOfferingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RenewOfferingErrorBody]:
        """Explicitly sets the quantity of devices to renew for an offering, starting from the effectiveDate of the next
        period. The API returns a NotEligible error if the user is not permitted to invoke the operation. If you must be
        able to invoke this operation, contact aws-devicefarm-support@amazon.com.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RenewOffering"),
            headers=[
                param[XAmzTargetRenewOfferingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=renew_offering_error_mapper,
            request_options=request_options,
        )

    async def schedule_run(
        self, x_amz_target: XAmzTargetScheduleRunOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ScheduleRunErrorBody]:
        """Schedules a run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ScheduleRun"),
            headers=[
                param[XAmzTargetScheduleRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=schedule_run_error_mapper,
            request_options=request_options,
        )

    async def stop_job(
        self, x_amz_target: XAmzTargetStopJobOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopJobErrorBody]:
        """Initiates a stop request for the current job. AWS Device Farm immediately stops the job on the device where
        tests have not started. You are not billed for this device. On the device where tests have started, setup suite
        and teardown suite tests run to completion on the device. You are billed for setup, teardown, and any tests that
        were in progress or already completed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopJob"),
            headers=[
                param[XAmzTargetStopJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_job_error_mapper,
            request_options=request_options,
        )

    async def stop_remote_access_session(
        self,
        x_amz_target: XAmzTargetStopRemoteAccessSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopRemoteAccessSessionErrorBody]:
        """Ends a specified remote access session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopRemoteAccessSession"),
            headers=[
                param[XAmzTargetStopRemoteAccessSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_remote_access_session_error_mapper,
            request_options=request_options,
        )

    async def stop_run(
        self, x_amz_target: XAmzTargetStopRunOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopRunErrorBody]:
        """Initiates a stop request for the current test run. AWS Device Farm immediately stops the run on devices where
        tests have not started. You are not billed for these devices. On devices where tests have started executing,
        setup suite and teardown suite tests run to completion on those devices. You are billed for setup, teardown, and
        any tests that were in progress or already completed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopRun"),
            headers=[
                param[XAmzTargetStopRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_run_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed. When a resource is deleted, the tags
        associated with that resource are also deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Deletes the specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_device_instance(
        self,
        x_amz_target: XAmzTargetUpdateDeviceInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDeviceInstanceErrorBody]:
        """Updates information about a private device instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDeviceInstance"),
            headers=[
                param[XAmzTargetUpdateDeviceInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_device_instance_error_mapper,
            request_options=request_options,
        )

    async def update_device_pool(
        self, x_amz_target: XAmzTargetUpdateDevicePoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDevicePoolErrorBody]:
        """Modifies the name, description, and rules in a device pool given the attributes and the pool ARN. Rule
        updates are all-or-nothing, meaning they can only be updated as a whole (or not at all).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDevicePool"),
            headers=[
                param[XAmzTargetUpdateDevicePoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_device_pool_error_mapper,
            request_options=request_options,
        )

    async def update_instance_profile(
        self,
        x_amz_target: XAmzTargetUpdateInstanceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateInstanceProfileErrorBody]:
        """Updates information about an existing private device instance profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateInstanceProfile"),
            headers=[
                param[XAmzTargetUpdateInstanceProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_instance_profile_error_mapper,
            request_options=request_options,
        )

    async def update_network_profile(
        self,
        x_amz_target: XAmzTargetUpdateNetworkProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateNetworkProfileErrorBody]:
        """Updates the network profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateNetworkProfile"),
            headers=[
                param[XAmzTargetUpdateNetworkProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_network_profile_error_mapper,
            request_options=request_options,
        )

    async def update_project(
        self, x_amz_target: XAmzTargetUpdateProjectOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateProjectErrorBody]:
        """Modifies the specified project name, given the project ARN and a new name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateProject"),
            headers=[
                param[XAmzTargetUpdateProjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_project_error_mapper,
            request_options=request_options,
        )

    async def update_test_grid_project(
        self,
        x_amz_target: XAmzTargetUpdateTestGridProjectOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateTestGridProjectErrorBody]:
        """Change details of a project.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTestGridProject"),
            headers=[
                param[XAmzTargetUpdateTestGridProjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_test_grid_project_error_mapper,
            request_options=request_options,
        )

    async def update_upload(
        self, x_amz_target: XAmzTargetUpdateUploadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateUploadErrorBody]:
        """Updates an uploaded test spec.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateUpload"),
            headers=[
                param[XAmzTargetUpdateUploadOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_upload_error_mapper,
            request_options=request_options,
        )

    async def update_vpce_configuration(
        self,
        x_amz_target: XAmzTargetUpdateVpceConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateVpceConfigurationErrorBody]:
        """Updates information about an Amazon Virtual Private Cloud (VPC) endpoint configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateVPCEConfiguration"),
            headers=[
                param[XAmzTargetUpdateVpceConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_vpce_configuration_error_mapper,
            request_options=request_options,
        )


AsyncClient = AsyncAwsDeviceFarmAwsDeviceFarmApiClient
