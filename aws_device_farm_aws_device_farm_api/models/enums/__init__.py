from .attribute import Attribute, AttributeOrStr
from .attribute_device_filter import AttributeDeviceFilter, AttributeDeviceFilterOrStr
from .availability import Availability, AvailabilityOrStr
from .billing_method import BillingMethod, BillingMethodOrStr
from .billing_method_remote_access_session import (
    BillingMethodRemoteAccessSession,
    BillingMethodRemoteAccessSessionOrStr,
)
from .billing_method_run import BillingMethodRun, BillingMethodRunOrStr
from .billing_method_schedule_run_configuration import (
    BillingMethodScheduleRunConfiguration,
    BillingMethodScheduleRunConfigurationOrStr,
)
from .category import Category, CategoryOrStr
from .currency_code import CurrencyCode, CurrencyCodeOrStr
from .form_factor import FormFactor, FormFactorOrStr
from .frequency import Frequency, FrequencyOrStr
from .insights_type import InsightsType, InsightsTypeOrStr
from .interaction_mode import InteractionMode, InteractionModeOrStr
from .operator import Operator, OperatorOrStr
from .operator_device_filter import OperatorDeviceFilter, OperatorDeviceFilterOrStr
from .platform import Platform, PlatformOrStr
from .platform_offering import PlatformOffering, PlatformOfferingOrStr
from .platform_run import PlatformRun, PlatformRunOrStr
from .result import Result, ResultOrStr
from .result_code import ResultCode, ResultCodeOrStr
from .result_job import ResultJob, ResultJobOrStr
from .result_problem import ResultProblem, ResultProblemOrStr
from .result_run import ResultRun, ResultRunOrStr
from .result_suite import ResultSuite, ResultSuiteOrStr
from .result_test import ResultTest, ResultTestOrStr
from .status import Status, StatusOrStr
from .status_device_instance import StatusDeviceInstance, StatusDeviceInstanceOrStr
from .status_job import StatusJob, StatusJobOrStr
from .status_job_insights import StatusJobInsights, StatusJobInsightsOrStr
from .status_list_test_grid_sessions_request import (
    StatusListTestGridSessionsRequest,
    StatusListTestGridSessionsRequestOrStr,
)
from .status_run import StatusRun, StatusRunOrStr
from .status_run_insights import StatusRunInsights, StatusRunInsightsOrStr
from .status_suite import StatusSuite, StatusSuiteOrStr
from .status_test import StatusTest, StatusTestOrStr
from .status_test_grid_session import StatusTestGridSession, StatusTestGridSessionOrStr
from .status_upload import StatusUpload, StatusUploadOrStr
from .test_type import TestType, TestTypeOrStr
from .type import Type, TypeOrStr
from .type_builtinfuzz import TypeBuiltinfuzz, TypeBuiltinfuzzOrStr
from .type_create_network_profile_request import TypeCreateNetworkProfileRequest, TypeCreateNetworkProfileRequestOrStr
from .type_create_upload_request import TypeCreateUploadRequest, TypeCreateUploadRequestOrStr
from .type_curated import TypeCurated, TypeCuratedOrStr
from .type_device_pool import TypeDevicePool, TypeDevicePoolOrStr
from .type_incompatibility_message import TypeIncompatibilityMessage, TypeIncompatibilityMessageOrStr
from .type_job import TypeJob, TypeJobOrStr
from .type_list_artifacts_request import TypeListArtifactsRequest, TypeListArtifactsRequestOrStr
from .type_list_device_pools_request import TypeListDevicePoolsRequest, TypeListDevicePoolsRequestOrStr
from .type_list_test_grid_session_artifacts_request import (
    TypeListTestGridSessionArtifactsRequest,
    TypeListTestGridSessionArtifactsRequestOrStr,
)
from .type_list_uploads_request import TypeListUploadsRequest, TypeListUploadsRequestOrStr
from .type_network_profile import TypeNetworkProfile, TypeNetworkProfileOrStr
from .type_offering import TypeOffering, TypeOfferingOrStr
from .type_offering_status import TypeOfferingStatus, TypeOfferingStatusOrStr
from .type_run import TypeRun, TypeRunOrStr
from .type_sample import TypeSample, TypeSampleOrStr
from .type_suite import TypeSuite, TypeSuiteOrStr
from .type_test_grid_session_artifact import TypeTestGridSessionArtifact, TypeTestGridSessionArtifactOrStr
from .type_upload import TypeUpload, TypeUploadOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_create_instance_profile import XAmzTargetCreateInstanceProfile, XAmzTargetCreateInstanceProfileOrStr
from .x_amz_target_create_network_profile import XAmzTargetCreateNetworkProfile, XAmzTargetCreateNetworkProfileOrStr
from .x_amz_target_create_project import XAmzTargetCreateProject, XAmzTargetCreateProjectOrStr
from .x_amz_target_create_remote_access_session import (
    XAmzTargetCreateRemoteAccessSession,
    XAmzTargetCreateRemoteAccessSessionOrStr,
)
from .x_amz_target_create_test_grid_project import XAmzTargetCreateTestGridProject, XAmzTargetCreateTestGridProjectOrStr
from .x_amz_target_create_test_grid_url import XAmzTargetCreateTestGridUrl, XAmzTargetCreateTestGridUrlOrStr
from .x_amz_target_create_upload import XAmzTargetCreateUpload, XAmzTargetCreateUploadOrStr
from .x_amz_target_create_vpce_configuration import (
    XAmzTargetCreateVpceConfiguration,
    XAmzTargetCreateVpceConfigurationOrStr,
)
from .x_amz_target_delete_device_pool import XAmzTargetDeleteDevicePool, XAmzTargetDeleteDevicePoolOrStr
from .x_amz_target_delete_instance_profile import XAmzTargetDeleteInstanceProfile, XAmzTargetDeleteInstanceProfileOrStr
from .x_amz_target_delete_network_profile import XAmzTargetDeleteNetworkProfile, XAmzTargetDeleteNetworkProfileOrStr
from .x_amz_target_delete_project import XAmzTargetDeleteProject, XAmzTargetDeleteProjectOrStr
from .x_amz_target_delete_remote_access_session import (
    XAmzTargetDeleteRemoteAccessSession,
    XAmzTargetDeleteRemoteAccessSessionOrStr,
)
from .x_amz_target_delete_run import XAmzTargetDeleteRun, XAmzTargetDeleteRunOrStr
from .x_amz_target_delete_test_grid_project import XAmzTargetDeleteTestGridProject, XAmzTargetDeleteTestGridProjectOrStr
from .x_amz_target_delete_upload import XAmzTargetDeleteUpload, XAmzTargetDeleteUploadOrStr
from .x_amz_target_delete_vpce_configuration import (
    XAmzTargetDeleteVpceConfiguration,
    XAmzTargetDeleteVpceConfigurationOrStr,
)
from .x_amz_target_get_account_settings import XAmzTargetGetAccountSettings, XAmzTargetGetAccountSettingsOrStr
from .x_amz_target_get_device import XAmzTargetGetDevice, XAmzTargetGetDeviceOrStr
from .x_amz_target_get_device_instance import XAmzTargetGetDeviceInstance, XAmzTargetGetDeviceInstanceOrStr
from .x_amz_target_get_device_pool import XAmzTargetGetDevicePool, XAmzTargetGetDevicePoolOrStr
from .x_amz_target_get_device_pool_compatibility import (
    XAmzTargetGetDevicePoolCompatibility,
    XAmzTargetGetDevicePoolCompatibilityOrStr,
)
from .x_amz_target_get_instance_profile import XAmzTargetGetInstanceProfile, XAmzTargetGetInstanceProfileOrStr
from .x_amz_target_get_job import XAmzTargetGetJob, XAmzTargetGetJobOrStr
from .x_amz_target_get_network_profile import XAmzTargetGetNetworkProfile, XAmzTargetGetNetworkProfileOrStr
from .x_amz_target_get_offering_status import XAmzTargetGetOfferingStatus, XAmzTargetGetOfferingStatusOrStr
from .x_amz_target_get_project import XAmzTargetGetProject, XAmzTargetGetProjectOrStr
from .x_amz_target_get_remote_access_session import (
    XAmzTargetGetRemoteAccessSession,
    XAmzTargetGetRemoteAccessSessionOrStr,
)
from .x_amz_target_get_run import XAmzTargetGetRun, XAmzTargetGetRunOrStr
from .x_amz_target_get_suite import XAmzTargetGetSuite, XAmzTargetGetSuiteOrStr
from .x_amz_target_get_test import XAmzTargetGetTest, XAmzTargetGetTestOrStr
from .x_amz_target_get_test_grid_project import XAmzTargetGetTestGridProject, XAmzTargetGetTestGridProjectOrStr
from .x_amz_target_get_test_grid_session import XAmzTargetGetTestGridSession, XAmzTargetGetTestGridSessionOrStr
from .x_amz_target_get_upload import XAmzTargetGetUpload, XAmzTargetGetUploadOrStr
from .x_amz_target_get_vpce_configuration import XAmzTargetGetVpceConfiguration, XAmzTargetGetVpceConfigurationOrStr
from .x_amz_target_install_to_remote_access_session import (
    XAmzTargetInstallToRemoteAccessSession,
    XAmzTargetInstallToRemoteAccessSessionOrStr,
)
from .x_amz_target_list_artifacts import XAmzTargetListArtifacts, XAmzTargetListArtifactsOrStr
from .x_amz_target_list_device_instances import XAmzTargetListDeviceInstances, XAmzTargetListDeviceInstancesOrStr
from .x_amz_target_list_device_pools import XAmzTargetListDevicePools, XAmzTargetListDevicePoolsOrStr
from .x_amz_target_list_devices import XAmzTargetListDevices, XAmzTargetListDevicesOrStr
from .x_amz_target_list_instance_profiles import XAmzTargetListInstanceProfiles, XAmzTargetListInstanceProfilesOrStr
from .x_amz_target_list_jobs import XAmzTargetListJobs, XAmzTargetListJobsOrStr
from .x_amz_target_list_network_profiles import XAmzTargetListNetworkProfiles, XAmzTargetListNetworkProfilesOrStr
from .x_amz_target_list_offering_promotions import (
    XAmzTargetListOfferingPromotions,
    XAmzTargetListOfferingPromotionsOrStr,
)
from .x_amz_target_list_offering_transactions import (
    XAmzTargetListOfferingTransactions,
    XAmzTargetListOfferingTransactionsOrStr,
)
from .x_amz_target_list_offerings import XAmzTargetListOfferings, XAmzTargetListOfferingsOrStr
from .x_amz_target_list_projects import XAmzTargetListProjects, XAmzTargetListProjectsOrStr
from .x_amz_target_list_remote_access_sessions import (
    XAmzTargetListRemoteAccessSessions,
    XAmzTargetListRemoteAccessSessionsOrStr,
)
from .x_amz_target_list_runs import XAmzTargetListRuns, XAmzTargetListRunsOrStr
from .x_amz_target_list_samples import XAmzTargetListSamples, XAmzTargetListSamplesOrStr
from .x_amz_target_list_suites import XAmzTargetListSuites, XAmzTargetListSuitesOrStr
from .x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResource, XAmzTargetListTagsForResourceOrStr
from .x_amz_target_list_test_grid_projects import XAmzTargetListTestGridProjects, XAmzTargetListTestGridProjectsOrStr
from .x_amz_target_list_test_grid_session_actions import (
    XAmzTargetListTestGridSessionActions,
    XAmzTargetListTestGridSessionActionsOrStr,
)
from .x_amz_target_list_test_grid_session_artifacts import (
    XAmzTargetListTestGridSessionArtifacts,
    XAmzTargetListTestGridSessionArtifactsOrStr,
)
from .x_amz_target_list_test_grid_sessions import XAmzTargetListTestGridSessions, XAmzTargetListTestGridSessionsOrStr
from .x_amz_target_list_tests import XAmzTargetListTests, XAmzTargetListTestsOrStr
from .x_amz_target_list_unique_problems import XAmzTargetListUniqueProblems, XAmzTargetListUniqueProblemsOrStr
from .x_amz_target_list_uploads import XAmzTargetListUploads, XAmzTargetListUploadsOrStr
from .x_amz_target_list_vpce_configurations import (
    XAmzTargetListVpceConfigurations,
    XAmzTargetListVpceConfigurationsOrStr,
)
from .x_amz_target_purchase_offering import XAmzTargetPurchaseOffering, XAmzTargetPurchaseOfferingOrStr
from .x_amz_target_renew_offering import XAmzTargetRenewOffering, XAmzTargetRenewOfferingOrStr
from .x_amz_target_schedule_run import XAmzTargetScheduleRun, XAmzTargetScheduleRunOrStr
from .x_amz_target_stop_job import XAmzTargetStopJob, XAmzTargetStopJobOrStr
from .x_amz_target_stop_remote_access_session import (
    XAmzTargetStopRemoteAccessSession,
    XAmzTargetStopRemoteAccessSessionOrStr,
)
from .x_amz_target_stop_run import XAmzTargetStopRun, XAmzTargetStopRunOrStr
from .x_amz_target_tag_resource import XAmzTargetTagResource, XAmzTargetTagResourceOrStr
from .x_amz_target_untag_resource import XAmzTargetUntagResource, XAmzTargetUntagResourceOrStr
from .x_amz_target_update_device_instance import XAmzTargetUpdateDeviceInstance, XAmzTargetUpdateDeviceInstanceOrStr
from .x_amz_target_update_device_pool import XAmzTargetUpdateDevicePool, XAmzTargetUpdateDevicePoolOrStr
from .x_amz_target_update_instance_profile import XAmzTargetUpdateInstanceProfile, XAmzTargetUpdateInstanceProfileOrStr
from .x_amz_target_update_network_profile import XAmzTargetUpdateNetworkProfile, XAmzTargetUpdateNetworkProfileOrStr
from .x_amz_target_update_project import XAmzTargetUpdateProject, XAmzTargetUpdateProjectOrStr
from .x_amz_target_update_test_grid_project import XAmzTargetUpdateTestGridProject, XAmzTargetUpdateTestGridProjectOrStr
from .x_amz_target_update_upload import XAmzTargetUpdateUpload, XAmzTargetUpdateUploadOrStr
from .x_amz_target_update_vpce_configuration import (
    XAmzTargetUpdateVpceConfiguration,
    XAmzTargetUpdateVpceConfigurationOrStr,
)

__all__ = [
    "Attribute",
    "AttributeDeviceFilter",
    "AttributeDeviceFilterOrStr",
    "AttributeOrStr",
    "Availability",
    "AvailabilityOrStr",
    "BillingMethod",
    "BillingMethodOrStr",
    "BillingMethodRemoteAccessSession",
    "BillingMethodRemoteAccessSessionOrStr",
    "BillingMethodRun",
    "BillingMethodRunOrStr",
    "BillingMethodScheduleRunConfiguration",
    "BillingMethodScheduleRunConfigurationOrStr",
    "Category",
    "CategoryOrStr",
    "CurrencyCode",
    "CurrencyCodeOrStr",
    "FormFactor",
    "FormFactorOrStr",
    "Frequency",
    "FrequencyOrStr",
    "InsightsType",
    "InsightsTypeOrStr",
    "InteractionMode",
    "InteractionModeOrStr",
    "Operator",
    "OperatorDeviceFilter",
    "OperatorDeviceFilterOrStr",
    "OperatorOrStr",
    "Platform",
    "PlatformOffering",
    "PlatformOfferingOrStr",
    "PlatformOrStr",
    "PlatformRun",
    "PlatformRunOrStr",
    "Result",
    "ResultCode",
    "ResultCodeOrStr",
    "ResultJob",
    "ResultJobOrStr",
    "ResultOrStr",
    "ResultProblem",
    "ResultProblemOrStr",
    "ResultRun",
    "ResultRunOrStr",
    "ResultSuite",
    "ResultSuiteOrStr",
    "ResultTest",
    "ResultTestOrStr",
    "Status",
    "StatusDeviceInstance",
    "StatusDeviceInstanceOrStr",
    "StatusJob",
    "StatusJobInsights",
    "StatusJobInsightsOrStr",
    "StatusJobOrStr",
    "StatusListTestGridSessionsRequest",
    "StatusListTestGridSessionsRequestOrStr",
    "StatusOrStr",
    "StatusRun",
    "StatusRunInsights",
    "StatusRunInsightsOrStr",
    "StatusRunOrStr",
    "StatusSuite",
    "StatusSuiteOrStr",
    "StatusTest",
    "StatusTestGridSession",
    "StatusTestGridSessionOrStr",
    "StatusTestOrStr",
    "StatusUpload",
    "StatusUploadOrStr",
    "TestType",
    "TestTypeOrStr",
    "Type",
    "TypeBuiltinfuzz",
    "TypeBuiltinfuzzOrStr",
    "TypeCreateNetworkProfileRequest",
    "TypeCreateNetworkProfileRequestOrStr",
    "TypeCreateUploadRequest",
    "TypeCreateUploadRequestOrStr",
    "TypeCurated",
    "TypeCuratedOrStr",
    "TypeDevicePool",
    "TypeDevicePoolOrStr",
    "TypeIncompatibilityMessage",
    "TypeIncompatibilityMessageOrStr",
    "TypeJob",
    "TypeJobOrStr",
    "TypeListArtifactsRequest",
    "TypeListArtifactsRequestOrStr",
    "TypeListDevicePoolsRequest",
    "TypeListDevicePoolsRequestOrStr",
    "TypeListTestGridSessionArtifactsRequest",
    "TypeListTestGridSessionArtifactsRequestOrStr",
    "TypeListUploadsRequest",
    "TypeListUploadsRequestOrStr",
    "TypeNetworkProfile",
    "TypeNetworkProfileOrStr",
    "TypeOffering",
    "TypeOfferingOrStr",
    "TypeOfferingStatus",
    "TypeOfferingStatusOrStr",
    "TypeOrStr",
    "TypeRun",
    "TypeRunOrStr",
    "TypeSample",
    "TypeSampleOrStr",
    "TypeSuite",
    "TypeSuiteOrStr",
    "TypeTestGridSessionArtifact",
    "TypeTestGridSessionArtifactOrStr",
    "TypeUpload",
    "TypeUploadOrStr",
    "XAmzTarget",
    "XAmzTargetCreateInstanceProfile",
    "XAmzTargetCreateInstanceProfileOrStr",
    "XAmzTargetCreateNetworkProfile",
    "XAmzTargetCreateNetworkProfileOrStr",
    "XAmzTargetCreateProject",
    "XAmzTargetCreateProjectOrStr",
    "XAmzTargetCreateRemoteAccessSession",
    "XAmzTargetCreateRemoteAccessSessionOrStr",
    "XAmzTargetCreateTestGridProject",
    "XAmzTargetCreateTestGridProjectOrStr",
    "XAmzTargetCreateTestGridUrl",
    "XAmzTargetCreateTestGridUrlOrStr",
    "XAmzTargetCreateUpload",
    "XAmzTargetCreateUploadOrStr",
    "XAmzTargetCreateVpceConfiguration",
    "XAmzTargetCreateVpceConfigurationOrStr",
    "XAmzTargetDeleteDevicePool",
    "XAmzTargetDeleteDevicePoolOrStr",
    "XAmzTargetDeleteInstanceProfile",
    "XAmzTargetDeleteInstanceProfileOrStr",
    "XAmzTargetDeleteNetworkProfile",
    "XAmzTargetDeleteNetworkProfileOrStr",
    "XAmzTargetDeleteProject",
    "XAmzTargetDeleteProjectOrStr",
    "XAmzTargetDeleteRemoteAccessSession",
    "XAmzTargetDeleteRemoteAccessSessionOrStr",
    "XAmzTargetDeleteRun",
    "XAmzTargetDeleteRunOrStr",
    "XAmzTargetDeleteTestGridProject",
    "XAmzTargetDeleteTestGridProjectOrStr",
    "XAmzTargetDeleteUpload",
    "XAmzTargetDeleteUploadOrStr",
    "XAmzTargetDeleteVpceConfiguration",
    "XAmzTargetDeleteVpceConfigurationOrStr",
    "XAmzTargetGetAccountSettings",
    "XAmzTargetGetAccountSettingsOrStr",
    "XAmzTargetGetDevice",
    "XAmzTargetGetDeviceInstance",
    "XAmzTargetGetDeviceInstanceOrStr",
    "XAmzTargetGetDeviceOrStr",
    "XAmzTargetGetDevicePool",
    "XAmzTargetGetDevicePoolCompatibility",
    "XAmzTargetGetDevicePoolCompatibilityOrStr",
    "XAmzTargetGetDevicePoolOrStr",
    "XAmzTargetGetInstanceProfile",
    "XAmzTargetGetInstanceProfileOrStr",
    "XAmzTargetGetJob",
    "XAmzTargetGetJobOrStr",
    "XAmzTargetGetNetworkProfile",
    "XAmzTargetGetNetworkProfileOrStr",
    "XAmzTargetGetOfferingStatus",
    "XAmzTargetGetOfferingStatusOrStr",
    "XAmzTargetGetProject",
    "XAmzTargetGetProjectOrStr",
    "XAmzTargetGetRemoteAccessSession",
    "XAmzTargetGetRemoteAccessSessionOrStr",
    "XAmzTargetGetRun",
    "XAmzTargetGetRunOrStr",
    "XAmzTargetGetSuite",
    "XAmzTargetGetSuiteOrStr",
    "XAmzTargetGetTest",
    "XAmzTargetGetTestGridProject",
    "XAmzTargetGetTestGridProjectOrStr",
    "XAmzTargetGetTestGridSession",
    "XAmzTargetGetTestGridSessionOrStr",
    "XAmzTargetGetTestOrStr",
    "XAmzTargetGetUpload",
    "XAmzTargetGetUploadOrStr",
    "XAmzTargetGetVpceConfiguration",
    "XAmzTargetGetVpceConfigurationOrStr",
    "XAmzTargetInstallToRemoteAccessSession",
    "XAmzTargetInstallToRemoteAccessSessionOrStr",
    "XAmzTargetListArtifacts",
    "XAmzTargetListArtifactsOrStr",
    "XAmzTargetListDeviceInstances",
    "XAmzTargetListDeviceInstancesOrStr",
    "XAmzTargetListDevicePools",
    "XAmzTargetListDevicePoolsOrStr",
    "XAmzTargetListDevices",
    "XAmzTargetListDevicesOrStr",
    "XAmzTargetListInstanceProfiles",
    "XAmzTargetListInstanceProfilesOrStr",
    "XAmzTargetListJobs",
    "XAmzTargetListJobsOrStr",
    "XAmzTargetListNetworkProfiles",
    "XAmzTargetListNetworkProfilesOrStr",
    "XAmzTargetListOfferingPromotions",
    "XAmzTargetListOfferingPromotionsOrStr",
    "XAmzTargetListOfferingTransactions",
    "XAmzTargetListOfferingTransactionsOrStr",
    "XAmzTargetListOfferings",
    "XAmzTargetListOfferingsOrStr",
    "XAmzTargetListProjects",
    "XAmzTargetListProjectsOrStr",
    "XAmzTargetListRemoteAccessSessions",
    "XAmzTargetListRemoteAccessSessionsOrStr",
    "XAmzTargetListRuns",
    "XAmzTargetListRunsOrStr",
    "XAmzTargetListSamples",
    "XAmzTargetListSamplesOrStr",
    "XAmzTargetListSuites",
    "XAmzTargetListSuitesOrStr",
    "XAmzTargetListTagsForResource",
    "XAmzTargetListTagsForResourceOrStr",
    "XAmzTargetListTestGridProjects",
    "XAmzTargetListTestGridProjectsOrStr",
    "XAmzTargetListTestGridSessionActions",
    "XAmzTargetListTestGridSessionActionsOrStr",
    "XAmzTargetListTestGridSessionArtifacts",
    "XAmzTargetListTestGridSessionArtifactsOrStr",
    "XAmzTargetListTestGridSessions",
    "XAmzTargetListTestGridSessionsOrStr",
    "XAmzTargetListTests",
    "XAmzTargetListTestsOrStr",
    "XAmzTargetListUniqueProblems",
    "XAmzTargetListUniqueProblemsOrStr",
    "XAmzTargetListUploads",
    "XAmzTargetListUploadsOrStr",
    "XAmzTargetListVpceConfigurations",
    "XAmzTargetListVpceConfigurationsOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetPurchaseOffering",
    "XAmzTargetPurchaseOfferingOrStr",
    "XAmzTargetRenewOffering",
    "XAmzTargetRenewOfferingOrStr",
    "XAmzTargetScheduleRun",
    "XAmzTargetScheduleRunOrStr",
    "XAmzTargetStopJob",
    "XAmzTargetStopJobOrStr",
    "XAmzTargetStopRemoteAccessSession",
    "XAmzTargetStopRemoteAccessSessionOrStr",
    "XAmzTargetStopRun",
    "XAmzTargetStopRunOrStr",
    "XAmzTargetTagResource",
    "XAmzTargetTagResourceOrStr",
    "XAmzTargetUntagResource",
    "XAmzTargetUntagResourceOrStr",
    "XAmzTargetUpdateDeviceInstance",
    "XAmzTargetUpdateDeviceInstanceOrStr",
    "XAmzTargetUpdateDevicePool",
    "XAmzTargetUpdateDevicePoolOrStr",
    "XAmzTargetUpdateInstanceProfile",
    "XAmzTargetUpdateInstanceProfileOrStr",
    "XAmzTargetUpdateNetworkProfile",
    "XAmzTargetUpdateNetworkProfileOrStr",
    "XAmzTargetUpdateProject",
    "XAmzTargetUpdateProjectOrStr",
    "XAmzTargetUpdateTestGridProject",
    "XAmzTargetUpdateTestGridProjectOrStr",
    "XAmzTargetUpdateUpload",
    "XAmzTargetUpdateUploadOrStr",
    "XAmzTargetUpdateVpceConfiguration",
    "XAmzTargetUpdateVpceConfigurationOrStr",
]
