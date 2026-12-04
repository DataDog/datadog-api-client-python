from datadog_api_client_synthetics.v2.model.api_error_response import APIErrorResponse
from datadog_api_client_synthetics.v2.model.deleted_suite_response_data import DeletedSuiteResponseData
from datadog_api_client_synthetics.v2.model.deleted_suite_response_data_attributes import (
    DeletedSuiteResponseDataAttributes,
)
from datadog_api_client_synthetics.v2.model.deleted_suites_request_delete import DeletedSuitesRequestDelete
from datadog_api_client_synthetics.v2.model.deleted_suites_request_delete_attributes import (
    DeletedSuitesRequestDeleteAttributes,
)
from datadog_api_client_synthetics.v2.model.deleted_suites_request_delete_request import (
    DeletedSuitesRequestDeleteRequest,
)
from datadog_api_client_synthetics.v2.model.deleted_suites_request_type import DeletedSuitesRequestType
from datadog_api_client_synthetics.v2.model.deleted_suites_response import DeletedSuitesResponse
from datadog_api_client_synthetics.v2.model.deleted_test_response_data import DeletedTestResponseData
from datadog_api_client_synthetics.v2.model.deleted_test_response_data_attributes import (
    DeletedTestResponseDataAttributes,
)
from datadog_api_client_synthetics.v2.model.deleted_tests_request_delete import DeletedTestsRequestDelete
from datadog_api_client_synthetics.v2.model.deleted_tests_request_delete_attributes import (
    DeletedTestsRequestDeleteAttributes,
)
from datadog_api_client_synthetics.v2.model.deleted_tests_request_delete_request import DeletedTestsRequestDeleteRequest
from datadog_api_client_synthetics.v2.model.deleted_tests_request_type import DeletedTestsRequestType
from datadog_api_client_synthetics.v2.model.deleted_tests_response import DeletedTestsResponse
from datadog_api_client_synthetics.v2.model.deleted_tests_response_type import DeletedTestsResponseType
from datadog_api_client_synthetics.v2.model.dem_batch_get_journeys_attributes import DemBatchGetJourneysAttributes
from datadog_api_client_synthetics.v2.model.dem_batch_get_journeys_data import DemBatchGetJourneysData
from datadog_api_client_synthetics.v2.model.dem_batch_get_journeys_request import DemBatchGetJourneysRequest
from datadog_api_client_synthetics.v2.model.dem_batch_get_journeys_request_type import DemBatchGetJourneysRequestType
from datadog_api_client_synthetics.v2.model.dem_create_journey_test_suite_attributes import (
    DemCreateJourneyTestSuiteAttributes,
)
from datadog_api_client_synthetics.v2.model.dem_create_journey_test_suite_data import DemCreateJourneyTestSuiteData
from datadog_api_client_synthetics.v2.model.dem_create_journey_test_suite_request import (
    DemCreateJourneyTestSuiteRequest,
)
from datadog_api_client_synthetics.v2.model.dem_create_journey_test_suite_request_type import (
    DemCreateJourneyTestSuiteRequestType,
)
from datadog_api_client_synthetics.v2.model.dem_inferred_journey_candidate_attributes import (
    DemInferredJourneyCandidateAttributes,
)
from datadog_api_client_synthetics.v2.model.dem_inferred_journey_candidate_data import DemInferredJourneyCandidateData
from datadog_api_client_synthetics.v2.model.dem_inferred_journey_ignored_attributes import (
    DemInferredJourneyIgnoredAttributes,
)
from datadog_api_client_synthetics.v2.model.dem_inferred_journey_ignored_data import DemInferredJourneyIgnoredData
from datadog_api_client_synthetics.v2.model.dem_inferred_journey_item import DemInferredJourneyItem
from datadog_api_client_synthetics.v2.model.dem_inferred_journey_status import DemInferredJourneyStatus
from datadog_api_client_synthetics.v2.model.dem_journey_create_attributes import DemJourneyCreateAttributes
from datadog_api_client_synthetics.v2.model.dem_journey_create_data import DemJourneyCreateData
from datadog_api_client_synthetics.v2.model.dem_journey_create_request import DemJourneyCreateRequest
from datadog_api_client_synthetics.v2.model.dem_journey_response import DemJourneyResponse
from datadog_api_client_synthetics.v2.model.dem_journey_response_attributes import DemJourneyResponseAttributes
from datadog_api_client_synthetics.v2.model.dem_journey_response_data import DemJourneyResponseData
from datadog_api_client_synthetics.v2.model.dem_journey_rum import DemJourneyRum
from datadog_api_client_synthetics.v2.model.dem_journey_test_suite_response import DemJourneyTestSuiteResponse
from datadog_api_client_synthetics.v2.model.dem_journey_test_suite_response_attributes import (
    DemJourneyTestSuiteResponseAttributes,
)
from datadog_api_client_synthetics.v2.model.dem_journey_test_suite_response_data import DemJourneyTestSuiteResponseData
from datadog_api_client_synthetics.v2.model.dem_journey_test_suite_type import DemJourneyTestSuiteType
from datadog_api_client_synthetics.v2.model.dem_journey_type import DemJourneyType
from datadog_api_client_synthetics.v2.model.dem_journeys_list_response import DemJourneysListResponse
from datadog_api_client_synthetics.v2.model.dem_recommended_test_attributes import DemRecommendedTestAttributes
from datadog_api_client_synthetics.v2.model.dem_recommended_test_config import DemRecommendedTestConfig
from datadog_api_client_synthetics.v2.model.dem_recommended_test_data import DemRecommendedTestData
from datadog_api_client_synthetics.v2.model.dem_recommended_test_type import DemRecommendedTestType
from datadog_api_client_synthetics.v2.model.dem_recommended_tests_response import DemRecommendedTestsResponse
from datadog_api_client_synthetics.v2.model.dem_rum_node import DemRumNode
from datadog_api_client_synthetics.v2.model.dem_rum_step import DemRumStep
from datadog_api_client_synthetics.v2.model.dem_rum_step_type import DemRumStepType
from datadog_api_client_synthetics.v2.model.dem_search_inferred_journeys_response import (
    DemSearchInferredJourneysResponse,
)
from datadog_api_client_synthetics.v2.model.dem_test_suite_nested import DemTestSuiteNested
from datadog_api_client_synthetics.v2.model.dem_user import DemUser
from datadog_api_client_synthetics.v2.model.dem_variant import DemVariant
from datadog_api_client_synthetics.v2.model.dem_variant_attributes import DemVariantAttributes
from datadog_api_client_synthetics.v2.model.dem_variant_request import DemVariantRequest
from datadog_api_client_synthetics.v2.model.dem_variant_request_data import DemVariantRequestData
from datadog_api_client_synthetics.v2.model.dem_variant_response import DemVariantResponse
from datadog_api_client_synthetics.v2.model.dem_variant_response_data import DemVariantResponseData
from datadog_api_client_synthetics.v2.model.dem_variant_type import DemVariantType
from datadog_api_client_synthetics.v2.model.global_variable_data import GlobalVariableData
from datadog_api_client_synthetics.v2.model.global_variable_json_patch_request import GlobalVariableJsonPatchRequest
from datadog_api_client_synthetics.v2.model.global_variable_json_patch_request_data import (
    GlobalVariableJsonPatchRequestData,
)
from datadog_api_client_synthetics.v2.model.global_variable_json_patch_request_data_attributes import (
    GlobalVariableJsonPatchRequestDataAttributes,
)
from datadog_api_client_synthetics.v2.model.global_variable_json_patch_type import GlobalVariableJsonPatchType
from datadog_api_client_synthetics.v2.model.global_variable_response import GlobalVariableResponse
from datadog_api_client_synthetics.v2.model.global_variable_type import GlobalVariableType
from datadog_api_client_synthetics.v2.model.jsonapi_error_item import JSONAPIErrorItem
from datadog_api_client_synthetics.v2.model.jsonapi_error_item_source import JSONAPIErrorItemSource
from datadog_api_client_synthetics.v2.model.jsonapi_error_response import JSONAPIErrorResponse
from datadog_api_client_synthetics.v2.model.json_patch_operation import JsonPatchOperation
from datadog_api_client_synthetics.v2.model.json_patch_operation_op import JsonPatchOperationOp
from datadog_api_client_synthetics.v2.model.on_demand_concurrency_cap import OnDemandConcurrencyCap
from datadog_api_client_synthetics.v2.model.on_demand_concurrency_cap_attributes import OnDemandConcurrencyCapAttributes
from datadog_api_client_synthetics.v2.model.on_demand_concurrency_cap_response import OnDemandConcurrencyCapResponse
from datadog_api_client_synthetics.v2.model.on_demand_concurrency_cap_type import OnDemandConcurrencyCapType
from datadog_api_client_synthetics.v2.model.suite_create_edit import SuiteCreateEdit
from datadog_api_client_synthetics.v2.model.suite_create_edit_request import SuiteCreateEditRequest
from datadog_api_client_synthetics.v2.model.suite_json_patch_request import SuiteJsonPatchRequest
from datadog_api_client_synthetics.v2.model.suite_json_patch_request_data import SuiteJsonPatchRequestData
from datadog_api_client_synthetics.v2.model.suite_json_patch_request_data_attributes import (
    SuiteJsonPatchRequestDataAttributes,
)
from datadog_api_client_synthetics.v2.model.suite_json_patch_type import SuiteJsonPatchType
from datadog_api_client_synthetics.v2.model.suite_search_response_type import SuiteSearchResponseType
from datadog_api_client_synthetics.v2.model.synthetics_api_multistep_parent_test_attributes import (
    SyntheticsApiMultistepParentTestAttributes,
)
from datadog_api_client_synthetics.v2.model.synthetics_api_multistep_parent_test_data import (
    SyntheticsApiMultistepParentTestData,
)
from datadog_api_client_synthetics.v2.model.synthetics_api_multistep_parent_test_type import (
    SyntheticsApiMultistepParentTestType,
)
from datadog_api_client_synthetics.v2.model.synthetics_api_multistep_parent_tests_response import (
    SyntheticsApiMultistepParentTestsResponse,
)
from datadog_api_client_synthetics.v2.model.synthetics_api_multistep_subtest_attributes import (
    SyntheticsApiMultistepSubtestAttributes,
)
from datadog_api_client_synthetics.v2.model.synthetics_api_multistep_subtest_data import (
    SyntheticsApiMultistepSubtestData,
)
from datadog_api_client_synthetics.v2.model.synthetics_api_multistep_subtest_type import (
    SyntheticsApiMultistepSubtestType,
)
from datadog_api_client_synthetics.v2.model.synthetics_api_multistep_subtests_response import (
    SyntheticsApiMultistepSubtestsResponse,
)
from datadog_api_client_synthetics.v2.model.synthetics_downtime_data import SyntheticsDowntimeData
from datadog_api_client_synthetics.v2.model.synthetics_downtime_data_attributes_request import (
    SyntheticsDowntimeDataAttributesRequest,
)
from datadog_api_client_synthetics.v2.model.synthetics_downtime_data_attributes_response import (
    SyntheticsDowntimeDataAttributesResponse,
)
from datadog_api_client_synthetics.v2.model.synthetics_downtime_data_request import SyntheticsDowntimeDataRequest
from datadog_api_client_synthetics.v2.model.synthetics_downtime_frequency import SyntheticsDowntimeFrequency
from datadog_api_client_synthetics.v2.model.synthetics_downtime_request import SyntheticsDowntimeRequest
from datadog_api_client_synthetics.v2.model.synthetics_downtime_resource_type import SyntheticsDowntimeResourceType
from datadog_api_client_synthetics.v2.model.synthetics_downtime_response import SyntheticsDowntimeResponse
from datadog_api_client_synthetics.v2.model.synthetics_downtime_time_slot_date import SyntheticsDowntimeTimeSlotDate
from datadog_api_client_synthetics.v2.model.synthetics_downtime_time_slot_recurrence_request import (
    SyntheticsDowntimeTimeSlotRecurrenceRequest,
)
from datadog_api_client_synthetics.v2.model.synthetics_downtime_time_slot_recurrence_response import (
    SyntheticsDowntimeTimeSlotRecurrenceResponse,
)
from datadog_api_client_synthetics.v2.model.synthetics_downtime_time_slot_request import (
    SyntheticsDowntimeTimeSlotRequest,
)
from datadog_api_client_synthetics.v2.model.synthetics_downtime_time_slot_response import (
    SyntheticsDowntimeTimeSlotResponse,
)
from datadog_api_client_synthetics.v2.model.synthetics_downtime_weekday import SyntheticsDowntimeWeekday
from datadog_api_client_synthetics.v2.model.synthetics_downtime_weekday_position import (
    SyntheticsDowntimeWeekdayPosition,
)
from datadog_api_client_synthetics.v2.model.synthetics_downtimes_response import SyntheticsDowntimesResponse
from datadog_api_client_synthetics.v2.model.synthetics_fast_test_result import SyntheticsFastTestResult
from datadog_api_client_synthetics.v2.model.synthetics_fast_test_result_attributes import (
    SyntheticsFastTestResultAttributes,
)
from datadog_api_client_synthetics.v2.model.synthetics_fast_test_result_data import SyntheticsFastTestResultData
from datadog_api_client_synthetics.v2.model.synthetics_fast_test_result_detail import SyntheticsFastTestResultDetail
from datadog_api_client_synthetics.v2.model.synthetics_fast_test_result_type import SyntheticsFastTestResultType
from datadog_api_client_synthetics.v2.model.synthetics_fast_test_sub_type import SyntheticsFastTestSubType
from datadog_api_client_synthetics.v2.model.synthetics_fast_test_type import SyntheticsFastTestType
from datadog_api_client_synthetics.v2.model.synthetics_global_variable import SyntheticsGlobalVariable
from datadog_api_client_synthetics.v2.model.synthetics_global_variable_attributes import (
    SyntheticsGlobalVariableAttributes,
)
from datadog_api_client_synthetics.v2.model.synthetics_global_variable_options import SyntheticsGlobalVariableOptions
from datadog_api_client_synthetics.v2.model.synthetics_global_variable_parse_test_options import (
    SyntheticsGlobalVariableParseTestOptions,
)
from datadog_api_client_synthetics.v2.model.synthetics_global_variable_parse_test_options_type import (
    SyntheticsGlobalVariableParseTestOptionsType,
)
from datadog_api_client_synthetics.v2.model.synthetics_global_variable_parser_type import (
    SyntheticsGlobalVariableParserType,
)
from datadog_api_client_synthetics.v2.model.synthetics_global_variable_totp_parameters import (
    SyntheticsGlobalVariableTOTPParameters,
)
from datadog_api_client_synthetics.v2.model.synthetics_global_variable_value import SyntheticsGlobalVariableValue
from datadog_api_client_synthetics.v2.model.synthetics_network_assertion import SyntheticsNetworkAssertion
from datadog_api_client_synthetics.v2.model.synthetics_network_assertion_jitter import SyntheticsNetworkAssertionJitter
from datadog_api_client_synthetics.v2.model.synthetics_network_assertion_jitter_type import (
    SyntheticsNetworkAssertionJitterType,
)
from datadog_api_client_synthetics.v2.model.synthetics_network_assertion_latency import (
    SyntheticsNetworkAssertionLatency,
)
from datadog_api_client_synthetics.v2.model.synthetics_network_assertion_latency_type import (
    SyntheticsNetworkAssertionLatencyType,
)
from datadog_api_client_synthetics.v2.model.synthetics_network_assertion_multi_network_hop import (
    SyntheticsNetworkAssertionMultiNetworkHop,
)
from datadog_api_client_synthetics.v2.model.synthetics_network_assertion_multi_network_hop_type import (
    SyntheticsNetworkAssertionMultiNetworkHopType,
)
from datadog_api_client_synthetics.v2.model.synthetics_network_assertion_operator import (
    SyntheticsNetworkAssertionOperator,
)
from datadog_api_client_synthetics.v2.model.synthetics_network_assertion_packet_loss_percentage import (
    SyntheticsNetworkAssertionPacketLossPercentage,
)
from datadog_api_client_synthetics.v2.model.synthetics_network_assertion_packet_loss_percentage_type import (
    SyntheticsNetworkAssertionPacketLossPercentageType,
)
from datadog_api_client_synthetics.v2.model.synthetics_network_assertion_property import (
    SyntheticsNetworkAssertionProperty,
)
from datadog_api_client_synthetics.v2.model.synthetics_network_test import SyntheticsNetworkTest
from datadog_api_client_synthetics.v2.model.synthetics_network_test_config import SyntheticsNetworkTestConfig
from datadog_api_client_synthetics.v2.model.synthetics_network_test_edit import SyntheticsNetworkTestEdit
from datadog_api_client_synthetics.v2.model.synthetics_network_test_edit_request import SyntheticsNetworkTestEditRequest
from datadog_api_client_synthetics.v2.model.synthetics_network_test_request import SyntheticsNetworkTestRequest
from datadog_api_client_synthetics.v2.model.synthetics_network_test_request_tcp_method import (
    SyntheticsNetworkTestRequestTCPMethod,
)
from datadog_api_client_synthetics.v2.model.synthetics_network_test_response import SyntheticsNetworkTestResponse
from datadog_api_client_synthetics.v2.model.synthetics_network_test_response_data import (
    SyntheticsNetworkTestResponseData,
)
from datadog_api_client_synthetics.v2.model.synthetics_network_test_response_type import (
    SyntheticsNetworkTestResponseType,
)
from datadog_api_client_synthetics.v2.model.synthetics_network_test_sub_type import SyntheticsNetworkTestSubType
from datadog_api_client_synthetics.v2.model.synthetics_network_test_type import SyntheticsNetworkTestType
from datadog_api_client_synthetics.v2.model.synthetics_poll_test_results_response import (
    SyntheticsPollTestResultsResponse,
)
from datadog_api_client_synthetics.v2.model.synthetics_suite import SyntheticsSuite
from datadog_api_client_synthetics.v2.model.synthetics_suite_options import SyntheticsSuiteOptions
from datadog_api_client_synthetics.v2.model.synthetics_suite_response import SyntheticsSuiteResponse
from datadog_api_client_synthetics.v2.model.synthetics_suite_response_data import SyntheticsSuiteResponseData
from datadog_api_client_synthetics.v2.model.synthetics_suite_search_response import SyntheticsSuiteSearchResponse
from datadog_api_client_synthetics.v2.model.synthetics_suite_search_response_data import (
    SyntheticsSuiteSearchResponseData,
)
from datadog_api_client_synthetics.v2.model.synthetics_suite_search_response_data_attributes import (
    SyntheticsSuiteSearchResponseDataAttributes,
)
from datadog_api_client_synthetics.v2.model.synthetics_suite_test import SyntheticsSuiteTest
from datadog_api_client_synthetics.v2.model.synthetics_suite_test_alerting_criticality import (
    SyntheticsSuiteTestAlertingCriticality,
)
from datadog_api_client_synthetics.v2.model.synthetics_suite_type import SyntheticsSuiteType
from datadog_api_client_synthetics.v2.model.synthetics_suite_types import SyntheticsSuiteTypes
from datadog_api_client_synthetics.v2.model.synthetics_test_file_abort_multipart_upload_request import (
    SyntheticsTestFileAbortMultipartUploadRequest,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_file_complete_multipart_upload_part import (
    SyntheticsTestFileCompleteMultipartUploadPart,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_file_complete_multipart_upload_request import (
    SyntheticsTestFileCompleteMultipartUploadRequest,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_file_download_request import (
    SyntheticsTestFileDownloadRequest,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_file_download_response import (
    SyntheticsTestFileDownloadResponse,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_file_multipart_presigned_urls_params import (
    SyntheticsTestFileMultipartPresignedUrlsParams,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_file_multipart_presigned_urls_part import (
    SyntheticsTestFileMultipartPresignedUrlsPart,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_file_multipart_presigned_urls_request import (
    SyntheticsTestFileMultipartPresignedUrlsRequest,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_file_multipart_presigned_urls_request_bucket_key_prefix import (
    SyntheticsTestFileMultipartPresignedUrlsRequestBucketKeyPrefix,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_file_multipart_presigned_urls_response import (
    SyntheticsTestFileMultipartPresignedUrlsResponse,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_latest_results_response import (
    SyntheticsTestLatestResultsResponse,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_options import SyntheticsTestOptions
from datadog_api_client_synthetics.v2.model.synthetics_test_options_monitor_options import (
    SyntheticsTestOptionsMonitorOptions,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_options_monitor_options_notification_preset_name import (
    SyntheticsTestOptionsMonitorOptionsNotificationPresetName,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_options_retry import SyntheticsTestOptionsRetry
from datadog_api_client_synthetics.v2.model.synthetics_test_options_scheduling import SyntheticsTestOptionsScheduling
from datadog_api_client_synthetics.v2.model.synthetics_test_options_scheduling_timeframe import (
    SyntheticsTestOptionsSchedulingTimeframe,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_parent_suite_attributes import (
    SyntheticsTestParentSuiteAttributes,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_parent_suite_data import SyntheticsTestParentSuiteData
from datadog_api_client_synthetics.v2.model.synthetics_test_parent_suite_type import SyntheticsTestParentSuiteType
from datadog_api_client_synthetics.v2.model.synthetics_test_parent_suites_response import (
    SyntheticsTestParentSuitesResponse,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_pause_status import SyntheticsTestPauseStatus
from datadog_api_client_synthetics.v2.model.synthetics_test_result_assertion_result import (
    SyntheticsTestResultAssertionResult,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_attributes import SyntheticsTestResultAttributes
from datadog_api_client_synthetics.v2.model.synthetics_test_result_batch import SyntheticsTestResultBatch
from datadog_api_client_synthetics.v2.model.synthetics_test_result_bounds import SyntheticsTestResultBounds
from datadog_api_client_synthetics.v2.model.synthetics_test_result_browser_error import SyntheticsTestResultBrowserError
from datadog_api_client_synthetics.v2.model.synthetics_test_result_bucket_keys import SyntheticsTestResultBucketKeys
from datadog_api_client_synthetics.v2.model.synthetics_test_result_ci import SyntheticsTestResultCI
from datadog_api_client_synthetics.v2.model.synthetics_test_result_ci_pipeline import SyntheticsTestResultCIPipeline
from datadog_api_client_synthetics.v2.model.synthetics_test_result_ci_provider import SyntheticsTestResultCIProvider
from datadog_api_client_synthetics.v2.model.synthetics_test_result_ci_stage import SyntheticsTestResultCIStage
from datadog_api_client_synthetics.v2.model.synthetics_test_result_cdn_cache_status import (
    SyntheticsTestResultCdnCacheStatus,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_cdn_provider_info import (
    SyntheticsTestResultCdnProviderInfo,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_cdn_resource import SyntheticsTestResultCdnResource
from datadog_api_client_synthetics.v2.model.synthetics_test_result_certificate import SyntheticsTestResultCertificate
from datadog_api_client_synthetics.v2.model.synthetics_test_result_certificate_validity import (
    SyntheticsTestResultCertificateValidity,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_data import SyntheticsTestResultData
from datadog_api_client_synthetics.v2.model.synthetics_test_result_detail import SyntheticsTestResultDetail
from datadog_api_client_synthetics.v2.model.synthetics_test_result_device import SyntheticsTestResultDevice
from datadog_api_client_synthetics.v2.model.synthetics_test_result_device_browser import (
    SyntheticsTestResultDeviceBrowser,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_device_platform import (
    SyntheticsTestResultDevicePlatform,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_device_resolution import (
    SyntheticsTestResultDeviceResolution,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_dns_record import SyntheticsTestResultDnsRecord
from datadog_api_client_synthetics.v2.model.synthetics_test_result_dns_resolution import (
    SyntheticsTestResultDnsResolution,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_dns_resolution_attempt import (
    SyntheticsTestResultDnsResolutionAttempt,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_duration import SyntheticsTestResultDuration
from datadog_api_client_synthetics.v2.model.synthetics_test_result_execution_info import (
    SyntheticsTestResultExecutionInfo,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_failure import SyntheticsTestResultFailure
from datadog_api_client_synthetics.v2.model.synthetics_test_result_file_ref import SyntheticsTestResultFileRef
from datadog_api_client_synthetics.v2.model.synthetics_test_result_git import SyntheticsTestResultGit
from datadog_api_client_synthetics.v2.model.synthetics_test_result_git_commit import SyntheticsTestResultGitCommit
from datadog_api_client_synthetics.v2.model.synthetics_test_result_git_user import SyntheticsTestResultGitUser
from datadog_api_client_synthetics.v2.model.synthetics_test_result_handshake import SyntheticsTestResultHandshake
from datadog_api_client_synthetics.v2.model.synthetics_test_result_health_check import SyntheticsTestResultHealthCheck
from datadog_api_client_synthetics.v2.model.synthetics_test_result_included_item import SyntheticsTestResultIncludedItem
from datadog_api_client_synthetics.v2.model.synthetics_test_result_location import SyntheticsTestResultLocation
from datadog_api_client_synthetics.v2.model.synthetics_test_result_netpath import SyntheticsTestResultNetpath
from datadog_api_client_synthetics.v2.model.synthetics_test_result_netpath_destination import (
    SyntheticsTestResultNetpathDestination,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_netpath_endpoint import (
    SyntheticsTestResultNetpathEndpoint,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_netpath_hop import SyntheticsTestResultNetpathHop
from datadog_api_client_synthetics.v2.model.synthetics_test_result_netstats import SyntheticsTestResultNetstats
from datadog_api_client_synthetics.v2.model.synthetics_test_result_netstats_hops import SyntheticsTestResultNetstatsHops
from datadog_api_client_synthetics.v2.model.synthetics_test_result_network_latency import (
    SyntheticsTestResultNetworkLatency,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_ocsp_certificate import (
    SyntheticsTestResultOCSPCertificate,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_ocsp_response import SyntheticsTestResultOCSPResponse
from datadog_api_client_synthetics.v2.model.synthetics_test_result_ocsp_updates import SyntheticsTestResultOCSPUpdates
from datadog_api_client_synthetics.v2.model.synthetics_test_result_parent_step import SyntheticsTestResultParentStep
from datadog_api_client_synthetics.v2.model.synthetics_test_result_parent_test import SyntheticsTestResultParentTest
from datadog_api_client_synthetics.v2.model.synthetics_test_result_redirect import SyntheticsTestResultRedirect
from datadog_api_client_synthetics.v2.model.synthetics_test_result_relationship_test import (
    SyntheticsTestResultRelationshipTest,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_relationship_test_data import (
    SyntheticsTestResultRelationshipTestData,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_relationships import (
    SyntheticsTestResultRelationships,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_request_info import SyntheticsTestResultRequestInfo
from datadog_api_client_synthetics.v2.model.synthetics_test_result_response import SyntheticsTestResultResponse
from datadog_api_client_synthetics.v2.model.synthetics_test_result_response_info import SyntheticsTestResultResponseInfo
from datadog_api_client_synthetics.v2.model.synthetics_test_result_router import SyntheticsTestResultRouter
from datadog_api_client_synthetics.v2.model.synthetics_test_result_rum_context import SyntheticsTestResultRumContext
from datadog_api_client_synthetics.v2.model.synthetics_test_result_run_type import SyntheticsTestResultRunType
from datadog_api_client_synthetics.v2.model.synthetics_test_result_status import SyntheticsTestResultStatus
from datadog_api_client_synthetics.v2.model.synthetics_test_result_step import SyntheticsTestResultStep
from datadog_api_client_synthetics.v2.model.synthetics_test_result_step_assertion_result import (
    SyntheticsTestResultStepAssertionResult,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_step_element_updates import (
    SyntheticsTestResultStepElementUpdates,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_steps_info import SyntheticsTestResultStepsInfo
from datadog_api_client_synthetics.v2.model.synthetics_test_result_sub_step import SyntheticsTestResultSubStep
from datadog_api_client_synthetics.v2.model.synthetics_test_result_sub_test import SyntheticsTestResultSubTest
from datadog_api_client_synthetics.v2.model.synthetics_test_result_summary_attributes import (
    SyntheticsTestResultSummaryAttributes,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_summary_data import SyntheticsTestResultSummaryData
from datadog_api_client_synthetics.v2.model.synthetics_test_result_summary_type import SyntheticsTestResultSummaryType
from datadog_api_client_synthetics.v2.model.synthetics_test_result_tab import SyntheticsTestResultTab
from datadog_api_client_synthetics.v2.model.synthetics_test_result_trace import SyntheticsTestResultTrace
from datadog_api_client_synthetics.v2.model.synthetics_test_result_traceroute_hop import (
    SyntheticsTestResultTracerouteHop,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_turn import SyntheticsTestResultTurn
from datadog_api_client_synthetics.v2.model.synthetics_test_result_turn_step import SyntheticsTestResultTurnStep
from datadog_api_client_synthetics.v2.model.synthetics_test_result_type import SyntheticsTestResultType
from datadog_api_client_synthetics.v2.model.synthetics_test_result_variable import SyntheticsTestResultVariable
from datadog_api_client_synthetics.v2.model.synthetics_test_result_variables import SyntheticsTestResultVariables
from datadog_api_client_synthetics.v2.model.synthetics_test_result_vitals_metrics import (
    SyntheticsTestResultVitalsMetrics,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_result_warning import SyntheticsTestResultWarning
from datadog_api_client_synthetics.v2.model.synthetics_test_result_web_socket_close import (
    SyntheticsTestResultWebSocketClose,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_sub_type import SyntheticsTestSubType
from datadog_api_client_synthetics.v2.model.synthetics_test_type import SyntheticsTestType
from datadog_api_client_synthetics.v2.model.synthetics_test_version_action_metadata import (
    SyntheticsTestVersionActionMetadata,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_version_attributes import SyntheticsTestVersionAttributes
from datadog_api_client_synthetics.v2.model.synthetics_test_version_author import SyntheticsTestVersionAuthor
from datadog_api_client_synthetics.v2.model.synthetics_test_version_change_attributes import (
    SyntheticsTestVersionChangeAttributes,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_version_change_data import SyntheticsTestVersionChangeData
from datadog_api_client_synthetics.v2.model.synthetics_test_version_change_metadata_item import (
    SyntheticsTestVersionChangeMetadataItem,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_version_change_type import SyntheticsTestVersionChangeType
from datadog_api_client_synthetics.v2.model.synthetics_test_version_data import SyntheticsTestVersionData
from datadog_api_client_synthetics.v2.model.synthetics_test_version_diff_patch_diff import (
    SyntheticsTestVersionDiffPatchDiff,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_version_diff_patches import SyntheticsTestVersionDiffPatches
from datadog_api_client_synthetics.v2.model.synthetics_test_version_history_meta import SyntheticsTestVersionHistoryMeta
from datadog_api_client_synthetics.v2.model.synthetics_test_version_history_response import (
    SyntheticsTestVersionHistoryResponse,
)
from datadog_api_client_synthetics.v2.model.synthetics_test_version_response import SyntheticsTestVersionResponse
from datadog_api_client_synthetics.v2.model.synthetics_test_version_type import SyntheticsTestVersionType
from datadog_api_client_synthetics.v2.model.synthetics_variable_parser import SyntheticsVariableParser

__all__ = [
    "APIErrorResponse",
    "DeletedSuiteResponseData",
    "DeletedSuiteResponseDataAttributes",
    "DeletedSuitesRequestDelete",
    "DeletedSuitesRequestDeleteAttributes",
    "DeletedSuitesRequestDeleteRequest",
    "DeletedSuitesRequestType",
    "DeletedSuitesResponse",
    "DeletedTestResponseData",
    "DeletedTestResponseDataAttributes",
    "DeletedTestsRequestDelete",
    "DeletedTestsRequestDeleteAttributes",
    "DeletedTestsRequestDeleteRequest",
    "DeletedTestsRequestType",
    "DeletedTestsResponse",
    "DeletedTestsResponseType",
    "DemBatchGetJourneysAttributes",
    "DemBatchGetJourneysData",
    "DemBatchGetJourneysRequest",
    "DemBatchGetJourneysRequestType",
    "DemCreateJourneyTestSuiteAttributes",
    "DemCreateJourneyTestSuiteData",
    "DemCreateJourneyTestSuiteRequest",
    "DemCreateJourneyTestSuiteRequestType",
    "DemInferredJourneyCandidateAttributes",
    "DemInferredJourneyCandidateData",
    "DemInferredJourneyIgnoredAttributes",
    "DemInferredJourneyIgnoredData",
    "DemInferredJourneyItem",
    "DemInferredJourneyStatus",
    "DemJourneyCreateAttributes",
    "DemJourneyCreateData",
    "DemJourneyCreateRequest",
    "DemJourneyResponse",
    "DemJourneyResponseAttributes",
    "DemJourneyResponseData",
    "DemJourneyRum",
    "DemJourneyTestSuiteResponse",
    "DemJourneyTestSuiteResponseAttributes",
    "DemJourneyTestSuiteResponseData",
    "DemJourneyTestSuiteType",
    "DemJourneyType",
    "DemJourneysListResponse",
    "DemRecommendedTestAttributes",
    "DemRecommendedTestConfig",
    "DemRecommendedTestData",
    "DemRecommendedTestType",
    "DemRecommendedTestsResponse",
    "DemRumNode",
    "DemRumStep",
    "DemRumStepType",
    "DemSearchInferredJourneysResponse",
    "DemTestSuiteNested",
    "DemUser",
    "DemVariant",
    "DemVariantAttributes",
    "DemVariantRequest",
    "DemVariantRequestData",
    "DemVariantResponse",
    "DemVariantResponseData",
    "DemVariantType",
    "GlobalVariableData",
    "GlobalVariableJsonPatchRequest",
    "GlobalVariableJsonPatchRequestData",
    "GlobalVariableJsonPatchRequestDataAttributes",
    "GlobalVariableJsonPatchType",
    "GlobalVariableResponse",
    "GlobalVariableType",
    "JSONAPIErrorItem",
    "JSONAPIErrorItemSource",
    "JSONAPIErrorResponse",
    "JsonPatchOperation",
    "JsonPatchOperationOp",
    "OnDemandConcurrencyCap",
    "OnDemandConcurrencyCapAttributes",
    "OnDemandConcurrencyCapResponse",
    "OnDemandConcurrencyCapType",
    "SuiteCreateEdit",
    "SuiteCreateEditRequest",
    "SuiteJsonPatchRequest",
    "SuiteJsonPatchRequestData",
    "SuiteJsonPatchRequestDataAttributes",
    "SuiteJsonPatchType",
    "SuiteSearchResponseType",
    "SyntheticsApiMultistepParentTestAttributes",
    "SyntheticsApiMultistepParentTestData",
    "SyntheticsApiMultistepParentTestType",
    "SyntheticsApiMultistepParentTestsResponse",
    "SyntheticsApiMultistepSubtestAttributes",
    "SyntheticsApiMultistepSubtestData",
    "SyntheticsApiMultistepSubtestType",
    "SyntheticsApiMultistepSubtestsResponse",
    "SyntheticsDowntimeData",
    "SyntheticsDowntimeDataAttributesRequest",
    "SyntheticsDowntimeDataAttributesResponse",
    "SyntheticsDowntimeDataRequest",
    "SyntheticsDowntimeFrequency",
    "SyntheticsDowntimeRequest",
    "SyntheticsDowntimeResourceType",
    "SyntheticsDowntimeResponse",
    "SyntheticsDowntimeTimeSlotDate",
    "SyntheticsDowntimeTimeSlotRecurrenceRequest",
    "SyntheticsDowntimeTimeSlotRecurrenceResponse",
    "SyntheticsDowntimeTimeSlotRequest",
    "SyntheticsDowntimeTimeSlotResponse",
    "SyntheticsDowntimeWeekday",
    "SyntheticsDowntimeWeekdayPosition",
    "SyntheticsDowntimesResponse",
    "SyntheticsFastTestResult",
    "SyntheticsFastTestResultAttributes",
    "SyntheticsFastTestResultData",
    "SyntheticsFastTestResultDetail",
    "SyntheticsFastTestResultType",
    "SyntheticsFastTestSubType",
    "SyntheticsFastTestType",
    "SyntheticsGlobalVariable",
    "SyntheticsGlobalVariableAttributes",
    "SyntheticsGlobalVariableOptions",
    "SyntheticsGlobalVariableParseTestOptions",
    "SyntheticsGlobalVariableParseTestOptionsType",
    "SyntheticsGlobalVariableParserType",
    "SyntheticsGlobalVariableTOTPParameters",
    "SyntheticsGlobalVariableValue",
    "SyntheticsNetworkAssertion",
    "SyntheticsNetworkAssertionJitter",
    "SyntheticsNetworkAssertionJitterType",
    "SyntheticsNetworkAssertionLatency",
    "SyntheticsNetworkAssertionLatencyType",
    "SyntheticsNetworkAssertionMultiNetworkHop",
    "SyntheticsNetworkAssertionMultiNetworkHopType",
    "SyntheticsNetworkAssertionOperator",
    "SyntheticsNetworkAssertionPacketLossPercentage",
    "SyntheticsNetworkAssertionPacketLossPercentageType",
    "SyntheticsNetworkAssertionProperty",
    "SyntheticsNetworkTest",
    "SyntheticsNetworkTestConfig",
    "SyntheticsNetworkTestEdit",
    "SyntheticsNetworkTestEditRequest",
    "SyntheticsNetworkTestRequest",
    "SyntheticsNetworkTestRequestTCPMethod",
    "SyntheticsNetworkTestResponse",
    "SyntheticsNetworkTestResponseData",
    "SyntheticsNetworkTestResponseType",
    "SyntheticsNetworkTestSubType",
    "SyntheticsNetworkTestType",
    "SyntheticsPollTestResultsResponse",
    "SyntheticsSuite",
    "SyntheticsSuiteOptions",
    "SyntheticsSuiteResponse",
    "SyntheticsSuiteResponseData",
    "SyntheticsSuiteSearchResponse",
    "SyntheticsSuiteSearchResponseData",
    "SyntheticsSuiteSearchResponseDataAttributes",
    "SyntheticsSuiteTest",
    "SyntheticsSuiteTestAlertingCriticality",
    "SyntheticsSuiteType",
    "SyntheticsSuiteTypes",
    "SyntheticsTestFileAbortMultipartUploadRequest",
    "SyntheticsTestFileCompleteMultipartUploadPart",
    "SyntheticsTestFileCompleteMultipartUploadRequest",
    "SyntheticsTestFileDownloadRequest",
    "SyntheticsTestFileDownloadResponse",
    "SyntheticsTestFileMultipartPresignedUrlsParams",
    "SyntheticsTestFileMultipartPresignedUrlsPart",
    "SyntheticsTestFileMultipartPresignedUrlsRequest",
    "SyntheticsTestFileMultipartPresignedUrlsRequestBucketKeyPrefix",
    "SyntheticsTestFileMultipartPresignedUrlsResponse",
    "SyntheticsTestLatestResultsResponse",
    "SyntheticsTestOptions",
    "SyntheticsTestOptionsMonitorOptions",
    "SyntheticsTestOptionsMonitorOptionsNotificationPresetName",
    "SyntheticsTestOptionsRetry",
    "SyntheticsTestOptionsScheduling",
    "SyntheticsTestOptionsSchedulingTimeframe",
    "SyntheticsTestParentSuiteAttributes",
    "SyntheticsTestParentSuiteData",
    "SyntheticsTestParentSuiteType",
    "SyntheticsTestParentSuitesResponse",
    "SyntheticsTestPauseStatus",
    "SyntheticsTestResultAssertionResult",
    "SyntheticsTestResultAttributes",
    "SyntheticsTestResultBatch",
    "SyntheticsTestResultBounds",
    "SyntheticsTestResultBrowserError",
    "SyntheticsTestResultBucketKeys",
    "SyntheticsTestResultCI",
    "SyntheticsTestResultCIPipeline",
    "SyntheticsTestResultCIProvider",
    "SyntheticsTestResultCIStage",
    "SyntheticsTestResultCdnCacheStatus",
    "SyntheticsTestResultCdnProviderInfo",
    "SyntheticsTestResultCdnResource",
    "SyntheticsTestResultCertificate",
    "SyntheticsTestResultCertificateValidity",
    "SyntheticsTestResultData",
    "SyntheticsTestResultDetail",
    "SyntheticsTestResultDevice",
    "SyntheticsTestResultDeviceBrowser",
    "SyntheticsTestResultDevicePlatform",
    "SyntheticsTestResultDeviceResolution",
    "SyntheticsTestResultDnsRecord",
    "SyntheticsTestResultDnsResolution",
    "SyntheticsTestResultDnsResolutionAttempt",
    "SyntheticsTestResultDuration",
    "SyntheticsTestResultExecutionInfo",
    "SyntheticsTestResultFailure",
    "SyntheticsTestResultFileRef",
    "SyntheticsTestResultGit",
    "SyntheticsTestResultGitCommit",
    "SyntheticsTestResultGitUser",
    "SyntheticsTestResultHandshake",
    "SyntheticsTestResultHealthCheck",
    "SyntheticsTestResultIncludedItem",
    "SyntheticsTestResultLocation",
    "SyntheticsTestResultNetpath",
    "SyntheticsTestResultNetpathDestination",
    "SyntheticsTestResultNetpathEndpoint",
    "SyntheticsTestResultNetpathHop",
    "SyntheticsTestResultNetstats",
    "SyntheticsTestResultNetstatsHops",
    "SyntheticsTestResultNetworkLatency",
    "SyntheticsTestResultOCSPCertificate",
    "SyntheticsTestResultOCSPResponse",
    "SyntheticsTestResultOCSPUpdates",
    "SyntheticsTestResultParentStep",
    "SyntheticsTestResultParentTest",
    "SyntheticsTestResultRedirect",
    "SyntheticsTestResultRelationshipTest",
    "SyntheticsTestResultRelationshipTestData",
    "SyntheticsTestResultRelationships",
    "SyntheticsTestResultRequestInfo",
    "SyntheticsTestResultResponse",
    "SyntheticsTestResultResponseInfo",
    "SyntheticsTestResultRouter",
    "SyntheticsTestResultRumContext",
    "SyntheticsTestResultRunType",
    "SyntheticsTestResultStatus",
    "SyntheticsTestResultStep",
    "SyntheticsTestResultStepAssertionResult",
    "SyntheticsTestResultStepElementUpdates",
    "SyntheticsTestResultStepsInfo",
    "SyntheticsTestResultSubStep",
    "SyntheticsTestResultSubTest",
    "SyntheticsTestResultSummaryAttributes",
    "SyntheticsTestResultSummaryData",
    "SyntheticsTestResultSummaryType",
    "SyntheticsTestResultTab",
    "SyntheticsTestResultTrace",
    "SyntheticsTestResultTracerouteHop",
    "SyntheticsTestResultTurn",
    "SyntheticsTestResultTurnStep",
    "SyntheticsTestResultType",
    "SyntheticsTestResultVariable",
    "SyntheticsTestResultVariables",
    "SyntheticsTestResultVitalsMetrics",
    "SyntheticsTestResultWarning",
    "SyntheticsTestResultWebSocketClose",
    "SyntheticsTestSubType",
    "SyntheticsTestType",
    "SyntheticsTestVersionActionMetadata",
    "SyntheticsTestVersionAttributes",
    "SyntheticsTestVersionAuthor",
    "SyntheticsTestVersionChangeAttributes",
    "SyntheticsTestVersionChangeData",
    "SyntheticsTestVersionChangeMetadataItem",
    "SyntheticsTestVersionChangeType",
    "SyntheticsTestVersionData",
    "SyntheticsTestVersionDiffPatchDiff",
    "SyntheticsTestVersionDiffPatches",
    "SyntheticsTestVersionHistoryMeta",
    "SyntheticsTestVersionHistoryResponse",
    "SyntheticsTestVersionResponse",
    "SyntheticsTestVersionType",
    "SyntheticsVariableParser",
]
