from datadog_api_client_synthetics.v1.model.api_error_response import APIErrorResponse
from datadog_api_client_synthetics.v1.model.creator import Creator
from datadog_api_client_synthetics.v1.model.jsonapi_error_item import JSONAPIErrorItem
from datadog_api_client_synthetics.v1.model.jsonapi_error_item_source import JSONAPIErrorItemSource
from datadog_api_client_synthetics.v1.model.jsonapi_error_response import JSONAPIErrorResponse
from datadog_api_client_synthetics.v1.model.slo_history_response_error_with_type import SLOHistoryResponseErrorWithType
from datadog_api_client_synthetics.v1.model.synthetics_api_step import SyntheticsAPIStep
from datadog_api_client_synthetics.v1.model.synthetics_api_subtest_step import SyntheticsAPISubtestStep
from datadog_api_client_synthetics.v1.model.synthetics_api_subtest_step_subtype import SyntheticsAPISubtestStepSubtype
from datadog_api_client_synthetics.v1.model.synthetics_api_test import SyntheticsAPITest
from datadog_api_client_synthetics.v1.model.synthetics_api_test_config import SyntheticsAPITestConfig
from datadog_api_client_synthetics.v1.model.synthetics_api_test_result_data import SyntheticsAPITestResultData
from datadog_api_client_synthetics.v1.model.synthetics_api_test_result_full import SyntheticsAPITestResultFull
from datadog_api_client_synthetics.v1.model.synthetics_api_test_result_full_check import (
    SyntheticsAPITestResultFullCheck,
)
from datadog_api_client_synthetics.v1.model.synthetics_api_test_result_short import SyntheticsAPITestResultShort
from datadog_api_client_synthetics.v1.model.synthetics_api_test_result_short_result import (
    SyntheticsAPITestResultShortResult,
)
from datadog_api_client_synthetics.v1.model.synthetics_api_test_step import SyntheticsAPITestStep
from datadog_api_client_synthetics.v1.model.synthetics_api_test_step_subtype import SyntheticsAPITestStepSubtype
from datadog_api_client_synthetics.v1.model.synthetics_api_test_type import SyntheticsAPITestType
from datadog_api_client_synthetics.v1.model.synthetics_api_wait_step import SyntheticsAPIWaitStep
from datadog_api_client_synthetics.v1.model.synthetics_api_wait_step_subtype import SyntheticsAPIWaitStepSubtype
from datadog_api_client_synthetics.v1.model.synthetics_api_test_failure_code import SyntheticsApiTestFailureCode
from datadog_api_client_synthetics.v1.model.synthetics_api_test_result_failure import SyntheticsApiTestResultFailure
from datadog_api_client_synthetics.v1.model.synthetics_assertion import SyntheticsAssertion
from datadog_api_client_synthetics.v1.model.synthetics_assertion_body_hash_operator import (
    SyntheticsAssertionBodyHashOperator,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_body_hash_target import (
    SyntheticsAssertionBodyHashTarget,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_body_hash_type import SyntheticsAssertionBodyHashType
from datadog_api_client_synthetics.v1.model.synthetics_assertion_json_path_operator import (
    SyntheticsAssertionJSONPathOperator,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_json_path_target import (
    SyntheticsAssertionJSONPathTarget,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_json_path_target_target import (
    SyntheticsAssertionJSONPathTargetTarget,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_json_schema_meta_schema import (
    SyntheticsAssertionJSONSchemaMetaSchema,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_json_schema_operator import (
    SyntheticsAssertionJSONSchemaOperator,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_json_schema_target import (
    SyntheticsAssertionJSONSchemaTarget,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_json_schema_target_target import (
    SyntheticsAssertionJSONSchemaTargetTarget,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_javascript import SyntheticsAssertionJavascript
from datadog_api_client_synthetics.v1.model.synthetics_assertion_javascript_type import (
    SyntheticsAssertionJavascriptType,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_mcp_respects_specification import (
    SyntheticsAssertionMCPRespectsSpecification,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_mcp_respects_specification_type import (
    SyntheticsAssertionMCPRespectsSpecificationType,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_mcp_server_capabilities_target import (
    SyntheticsAssertionMCPServerCapabilitiesTarget,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_mcp_server_capabilities_type import (
    SyntheticsAssertionMCPServerCapabilitiesType,
)
from datadog_api_client_synthetics.v1.model.synthetics_assertion_operator import SyntheticsAssertionOperator
from datadog_api_client_synthetics.v1.model.synthetics_assertion_target import SyntheticsAssertionTarget
from datadog_api_client_synthetics.v1.model.synthetics_assertion_target_value import SyntheticsAssertionTargetValue
from datadog_api_client_synthetics.v1.model.synthetics_assertion_timings_scope import SyntheticsAssertionTimingsScope
from datadog_api_client_synthetics.v1.model.synthetics_assertion_type import SyntheticsAssertionType
from datadog_api_client_synthetics.v1.model.synthetics_assertion_x_path_operator import SyntheticsAssertionXPathOperator
from datadog_api_client_synthetics.v1.model.synthetics_assertion_x_path_target import SyntheticsAssertionXPathTarget
from datadog_api_client_synthetics.v1.model.synthetics_assertion_x_path_target_target import (
    SyntheticsAssertionXPathTargetTarget,
)
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth import SyntheticsBasicAuth
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_digest import SyntheticsBasicAuthDigest
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_digest_type import SyntheticsBasicAuthDigestType
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_jwt import SyntheticsBasicAuthJWT
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_jwt_add_claims import SyntheticsBasicAuthJWTAddClaims
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_jwt_algorithm import SyntheticsBasicAuthJWTAlgorithm
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_jwt_type import SyntheticsBasicAuthJWTType
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_ntlm import SyntheticsBasicAuthNTLM
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_ntlm_type import SyntheticsBasicAuthNTLMType
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_oauth_client import SyntheticsBasicAuthOauthClient
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_oauth_client_type import (
    SyntheticsBasicAuthOauthClientType,
)
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_oauth_rop import SyntheticsBasicAuthOauthROP
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_oauth_rop_type import SyntheticsBasicAuthOauthROPType
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_oauth_token_api_authentication import (
    SyntheticsBasicAuthOauthTokenApiAuthentication,
)
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_sigv4 import SyntheticsBasicAuthSigv4
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_sigv4_type import SyntheticsBasicAuthSigv4Type
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_web import SyntheticsBasicAuthWeb
from datadog_api_client_synthetics.v1.model.synthetics_basic_auth_web_type import SyntheticsBasicAuthWebType
from datadog_api_client_synthetics.v1.model.synthetics_batch_details import SyntheticsBatchDetails
from datadog_api_client_synthetics.v1.model.synthetics_batch_details_data import SyntheticsBatchDetailsData
from datadog_api_client_synthetics.v1.model.synthetics_batch_result import SyntheticsBatchResult
from datadog_api_client_synthetics.v1.model.synthetics_batch_status import SyntheticsBatchStatus
from datadog_api_client_synthetics.v1.model.synthetics_browser_error import SyntheticsBrowserError
from datadog_api_client_synthetics.v1.model.synthetics_browser_error_type import SyntheticsBrowserErrorType
from datadog_api_client_synthetics.v1.model.synthetics_browser_test import SyntheticsBrowserTest
from datadog_api_client_synthetics.v1.model.synthetics_browser_test_config import SyntheticsBrowserTestConfig
from datadog_api_client_synthetics.v1.model.synthetics_browser_test_failure_code import SyntheticsBrowserTestFailureCode
from datadog_api_client_synthetics.v1.model.synthetics_browser_test_result_data import SyntheticsBrowserTestResultData
from datadog_api_client_synthetics.v1.model.synthetics_browser_test_result_failure import (
    SyntheticsBrowserTestResultFailure,
)
from datadog_api_client_synthetics.v1.model.synthetics_browser_test_result_full import SyntheticsBrowserTestResultFull
from datadog_api_client_synthetics.v1.model.synthetics_browser_test_result_full_check import (
    SyntheticsBrowserTestResultFullCheck,
)
from datadog_api_client_synthetics.v1.model.synthetics_browser_test_result_short import SyntheticsBrowserTestResultShort
from datadog_api_client_synthetics.v1.model.synthetics_browser_test_result_short_result import (
    SyntheticsBrowserTestResultShortResult,
)
from datadog_api_client_synthetics.v1.model.synthetics_browser_test_rum_settings import SyntheticsBrowserTestRumSettings
from datadog_api_client_synthetics.v1.model.synthetics_browser_test_type import SyntheticsBrowserTestType
from datadog_api_client_synthetics.v1.model.synthetics_browser_variable import SyntheticsBrowserVariable
from datadog_api_client_synthetics.v1.model.synthetics_browser_variable_type import SyntheticsBrowserVariableType
from datadog_api_client_synthetics.v1.model.synthetics_ci_batch_metadata import SyntheticsCIBatchMetadata
from datadog_api_client_synthetics.v1.model.synthetics_ci_batch_metadata_ci import SyntheticsCIBatchMetadataCI
from datadog_api_client_synthetics.v1.model.synthetics_ci_batch_metadata_git import SyntheticsCIBatchMetadataGit
from datadog_api_client_synthetics.v1.model.synthetics_ci_batch_metadata_pipeline import (
    SyntheticsCIBatchMetadataPipeline,
)
from datadog_api_client_synthetics.v1.model.synthetics_ci_batch_metadata_provider import (
    SyntheticsCIBatchMetadataProvider,
)
from datadog_api_client_synthetics.v1.model.synthetics_ci_test import SyntheticsCITest
from datadog_api_client_synthetics.v1.model.synthetics_ci_test_body import SyntheticsCITestBody
from datadog_api_client_synthetics.v1.model.synthetics_check_type import SyntheticsCheckType
from datadog_api_client_synthetics.v1.model.synthetics_config_variable import SyntheticsConfigVariable
from datadog_api_client_synthetics.v1.model.synthetics_config_variable_type import SyntheticsConfigVariableType
from datadog_api_client_synthetics.v1.model.synthetics_core_web_vitals import SyntheticsCoreWebVitals
from datadog_api_client_synthetics.v1.model.synthetics_delete_tests_payload import SyntheticsDeleteTestsPayload
from datadog_api_client_synthetics.v1.model.synthetics_delete_tests_response import SyntheticsDeleteTestsResponse
from datadog_api_client_synthetics.v1.model.synthetics_deleted_test import SyntheticsDeletedTest
from datadog_api_client_synthetics.v1.model.synthetics_device import SyntheticsDevice
from datadog_api_client_synthetics.v1.model.synthetics_fetch_uptimes_payload import SyntheticsFetchUptimesPayload
from datadog_api_client_synthetics.v1.model.synthetics_get_api_test_latest_results_response import (
    SyntheticsGetAPITestLatestResultsResponse,
)
from datadog_api_client_synthetics.v1.model.synthetics_get_browser_test_latest_results_response import (
    SyntheticsGetBrowserTestLatestResultsResponse,
)
from datadog_api_client_synthetics.v1.model.synthetics_global_variable import SyntheticsGlobalVariable
from datadog_api_client_synthetics.v1.model.synthetics_global_variable_attributes import (
    SyntheticsGlobalVariableAttributes,
)
from datadog_api_client_synthetics.v1.model.synthetics_global_variable_options import SyntheticsGlobalVariableOptions
from datadog_api_client_synthetics.v1.model.synthetics_global_variable_parse_test_options import (
    SyntheticsGlobalVariableParseTestOptions,
)
from datadog_api_client_synthetics.v1.model.synthetics_global_variable_parse_test_options_type import (
    SyntheticsGlobalVariableParseTestOptionsType,
)
from datadog_api_client_synthetics.v1.model.synthetics_global_variable_parser_type import (
    SyntheticsGlobalVariableParserType,
)
from datadog_api_client_synthetics.v1.model.synthetics_global_variable_request import SyntheticsGlobalVariableRequest
from datadog_api_client_synthetics.v1.model.synthetics_global_variable_totp_parameters import (
    SyntheticsGlobalVariableTOTPParameters,
)
from datadog_api_client_synthetics.v1.model.synthetics_global_variable_value import SyntheticsGlobalVariableValue
from datadog_api_client_synthetics.v1.model.synthetics_list_global_variables_response import (
    SyntheticsListGlobalVariablesResponse,
)
from datadog_api_client_synthetics.v1.model.synthetics_list_tests_response import SyntheticsListTestsResponse
from datadog_api_client_synthetics.v1.model.synthetics_local_variable_parsing_options_type import (
    SyntheticsLocalVariableParsingOptionsType,
)
from datadog_api_client_synthetics.v1.model.synthetics_location import SyntheticsLocation
from datadog_api_client_synthetics.v1.model.synthetics_locations import SyntheticsLocations
from datadog_api_client_synthetics.v1.model.synthetics_mcp_protocol_version import SyntheticsMCPProtocolVersion
from datadog_api_client_synthetics.v1.model.synthetics_mcp_server_capability import SyntheticsMCPServerCapability
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step import SyntheticsMobileStep
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step_params import SyntheticsMobileStepParams
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step_params_direction import (
    SyntheticsMobileStepParamsDirection,
)
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step_params_element import (
    SyntheticsMobileStepParamsElement,
)
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step_params_element_context_type import (
    SyntheticsMobileStepParamsElementContextType,
)
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step_params_element_relative_position import (
    SyntheticsMobileStepParamsElementRelativePosition,
)
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step_params_element_user_locator import (
    SyntheticsMobileStepParamsElementUserLocator,
)
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step_params_element_user_locator_values_items import (
    SyntheticsMobileStepParamsElementUserLocatorValuesItems,
)
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step_params_element_user_locator_values_items_type import (
    SyntheticsMobileStepParamsElementUserLocatorValuesItemsType,
)
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step_params_positions_items import (
    SyntheticsMobileStepParamsPositionsItems,
)
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step_params_value import SyntheticsMobileStepParamsValue
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step_params_variable import (
    SyntheticsMobileStepParamsVariable,
)
from datadog_api_client_synthetics.v1.model.synthetics_mobile_step_type import SyntheticsMobileStepType
from datadog_api_client_synthetics.v1.model.synthetics_mobile_test import SyntheticsMobileTest
from datadog_api_client_synthetics.v1.model.synthetics_mobile_test_config import SyntheticsMobileTestConfig
from datadog_api_client_synthetics.v1.model.synthetics_mobile_test_initial_application_arguments import (
    SyntheticsMobileTestInitialApplicationArguments,
)
from datadog_api_client_synthetics.v1.model.synthetics_mobile_test_options import SyntheticsMobileTestOptions
from datadog_api_client_synthetics.v1.model.synthetics_mobile_test_type import SyntheticsMobileTestType
from datadog_api_client_synthetics.v1.model.synthetics_mobile_tests_mobile_application import (
    SyntheticsMobileTestsMobileApplication,
)
from datadog_api_client_synthetics.v1.model.synthetics_mobile_tests_mobile_application_reference_type import (
    SyntheticsMobileTestsMobileApplicationReferenceType,
)
from datadog_api_client_synthetics.v1.model.synthetics_parsing_options import SyntheticsParsingOptions
from datadog_api_client_synthetics.v1.model.synthetics_patch_test_body import SyntheticsPatchTestBody
from datadog_api_client_synthetics.v1.model.synthetics_patch_test_operation import SyntheticsPatchTestOperation
from datadog_api_client_synthetics.v1.model.synthetics_patch_test_operation_name import SyntheticsPatchTestOperationName
from datadog_api_client_synthetics.v1.model.synthetics_playing_tab import SyntheticsPlayingTab
from datadog_api_client_synthetics.v1.model.synthetics_private_location import SyntheticsPrivateLocation
from datadog_api_client_synthetics.v1.model.synthetics_private_location_creation_response import (
    SyntheticsPrivateLocationCreationResponse,
)
from datadog_api_client_synthetics.v1.model.synthetics_private_location_creation_response_result_encryption import (
    SyntheticsPrivateLocationCreationResponseResultEncryption,
)
from datadog_api_client_synthetics.v1.model.synthetics_private_location_metadata import (
    SyntheticsPrivateLocationMetadata,
)
from datadog_api_client_synthetics.v1.model.synthetics_private_location_secrets import SyntheticsPrivateLocationSecrets
from datadog_api_client_synthetics.v1.model.synthetics_private_location_secrets_authentication import (
    SyntheticsPrivateLocationSecretsAuthentication,
)
from datadog_api_client_synthetics.v1.model.synthetics_private_location_secrets_config_decryption import (
    SyntheticsPrivateLocationSecretsConfigDecryption,
)
from datadog_api_client_synthetics.v1.model.synthetics_restricted_roles import SyntheticsRestrictedRoles
from datadog_api_client_synthetics.v1.model.synthetics_ssl_certificate import SyntheticsSSLCertificate
from datadog_api_client_synthetics.v1.model.synthetics_ssl_certificate_issuer import SyntheticsSSLCertificateIssuer
from datadog_api_client_synthetics.v1.model.synthetics_ssl_certificate_subject import SyntheticsSSLCertificateSubject
from datadog_api_client_synthetics.v1.model.synthetics_step import SyntheticsStep
from datadog_api_client_synthetics.v1.model.synthetics_step_detail import SyntheticsStepDetail
from datadog_api_client_synthetics.v1.model.synthetics_step_detail_warning import SyntheticsStepDetailWarning
from datadog_api_client_synthetics.v1.model.synthetics_step_type import SyntheticsStepType
from datadog_api_client_synthetics.v1.model.synthetics_test_call_type import SyntheticsTestCallType
from datadog_api_client_synthetics.v1.model.synthetics_test_ci_options import SyntheticsTestCiOptions
from datadog_api_client_synthetics.v1.model.synthetics_test_config import SyntheticsTestConfig
from datadog_api_client_synthetics.v1.model.synthetics_test_details import SyntheticsTestDetails
from datadog_api_client_synthetics.v1.model.synthetics_test_details_sub_type import SyntheticsTestDetailsSubType
from datadog_api_client_synthetics.v1.model.synthetics_test_details_type import SyntheticsTestDetailsType
from datadog_api_client_synthetics.v1.model.synthetics_test_details_without_steps import (
    SyntheticsTestDetailsWithoutSteps,
)
from datadog_api_client_synthetics.v1.model.synthetics_test_execution_rule import SyntheticsTestExecutionRule
from datadog_api_client_synthetics.v1.model.synthetics_test_headers import SyntheticsTestHeaders
from datadog_api_client_synthetics.v1.model.synthetics_test_metadata import SyntheticsTestMetadata
from datadog_api_client_synthetics.v1.model.synthetics_test_monitor_status import SyntheticsTestMonitorStatus
from datadog_api_client_synthetics.v1.model.synthetics_test_options import SyntheticsTestOptions
from datadog_api_client_synthetics.v1.model.synthetics_test_options_http_version import SyntheticsTestOptionsHTTPVersion
from datadog_api_client_synthetics.v1.model.synthetics_test_options_monitor_options import (
    SyntheticsTestOptionsMonitorOptions,
)
from datadog_api_client_synthetics.v1.model.synthetics_test_options_monitor_options_notification_preset_name import (
    SyntheticsTestOptionsMonitorOptionsNotificationPresetName,
)
from datadog_api_client_synthetics.v1.model.synthetics_test_options_retry import SyntheticsTestOptionsRetry
from datadog_api_client_synthetics.v1.model.synthetics_test_options_scheduling import SyntheticsTestOptionsScheduling
from datadog_api_client_synthetics.v1.model.synthetics_test_options_scheduling_timeframe import (
    SyntheticsTestOptionsSchedulingTimeframe,
)
from datadog_api_client_synthetics.v1.model.synthetics_test_pause_status import SyntheticsTestPauseStatus
from datadog_api_client_synthetics.v1.model.synthetics_test_process_status import SyntheticsTestProcessStatus
from datadog_api_client_synthetics.v1.model.synthetics_test_request import SyntheticsTestRequest
from datadog_api_client_synthetics.v1.model.synthetics_test_request_body_file import SyntheticsTestRequestBodyFile
from datadog_api_client_synthetics.v1.model.synthetics_test_request_body_type import SyntheticsTestRequestBodyType
from datadog_api_client_synthetics.v1.model.synthetics_test_request_certificate import SyntheticsTestRequestCertificate
from datadog_api_client_synthetics.v1.model.synthetics_test_request_certificate_item import (
    SyntheticsTestRequestCertificateItem,
)
from datadog_api_client_synthetics.v1.model.synthetics_test_request_dns_server_port import (
    SyntheticsTestRequestDNSServerPort,
)
from datadog_api_client_synthetics.v1.model.synthetics_test_request_port import SyntheticsTestRequestPort
from datadog_api_client_synthetics.v1.model.synthetics_test_request_proxy import SyntheticsTestRequestProxy
from datadog_api_client_synthetics.v1.model.synthetics_test_restriction_policy_binding import (
    SyntheticsTestRestrictionPolicyBinding,
)
from datadog_api_client_synthetics.v1.model.synthetics_test_restriction_policy_binding_relation import (
    SyntheticsTestRestrictionPolicyBindingRelation,
)
from datadog_api_client_synthetics.v1.model.synthetics_test_uptime import SyntheticsTestUptime
from datadog_api_client_synthetics.v1.model.synthetics_timing import SyntheticsTiming
from datadog_api_client_synthetics.v1.model.synthetics_trigger_body import SyntheticsTriggerBody
from datadog_api_client_synthetics.v1.model.synthetics_trigger_ci_test_location import SyntheticsTriggerCITestLocation
from datadog_api_client_synthetics.v1.model.synthetics_trigger_ci_test_run_result import (
    SyntheticsTriggerCITestRunResult,
)
from datadog_api_client_synthetics.v1.model.synthetics_trigger_ci_tests_response import SyntheticsTriggerCITestsResponse
from datadog_api_client_synthetics.v1.model.synthetics_trigger_test import SyntheticsTriggerTest
from datadog_api_client_synthetics.v1.model.synthetics_update_test_pause_status_payload import (
    SyntheticsUpdateTestPauseStatusPayload,
)
from datadog_api_client_synthetics.v1.model.synthetics_uptime import SyntheticsUptime
from datadog_api_client_synthetics.v1.model.synthetics_variable_parser import SyntheticsVariableParser
from datadog_api_client_synthetics.v1.model.synthetics_warning_type import SyntheticsWarningType

__all__ = [
    "APIErrorResponse",
    "Creator",
    "JSONAPIErrorItem",
    "JSONAPIErrorItemSource",
    "JSONAPIErrorResponse",
    "SLOHistoryResponseErrorWithType",
    "SyntheticsAPIStep",
    "SyntheticsAPISubtestStep",
    "SyntheticsAPISubtestStepSubtype",
    "SyntheticsAPITest",
    "SyntheticsAPITestConfig",
    "SyntheticsAPITestResultData",
    "SyntheticsAPITestResultFull",
    "SyntheticsAPITestResultFullCheck",
    "SyntheticsAPITestResultShort",
    "SyntheticsAPITestResultShortResult",
    "SyntheticsAPITestStep",
    "SyntheticsAPITestStepSubtype",
    "SyntheticsAPITestType",
    "SyntheticsAPIWaitStep",
    "SyntheticsAPIWaitStepSubtype",
    "SyntheticsApiTestFailureCode",
    "SyntheticsApiTestResultFailure",
    "SyntheticsAssertion",
    "SyntheticsAssertionBodyHashOperator",
    "SyntheticsAssertionBodyHashTarget",
    "SyntheticsAssertionBodyHashType",
    "SyntheticsAssertionJSONPathOperator",
    "SyntheticsAssertionJSONPathTarget",
    "SyntheticsAssertionJSONPathTargetTarget",
    "SyntheticsAssertionJSONSchemaMetaSchema",
    "SyntheticsAssertionJSONSchemaOperator",
    "SyntheticsAssertionJSONSchemaTarget",
    "SyntheticsAssertionJSONSchemaTargetTarget",
    "SyntheticsAssertionJavascript",
    "SyntheticsAssertionJavascriptType",
    "SyntheticsAssertionMCPRespectsSpecification",
    "SyntheticsAssertionMCPRespectsSpecificationType",
    "SyntheticsAssertionMCPServerCapabilitiesTarget",
    "SyntheticsAssertionMCPServerCapabilitiesType",
    "SyntheticsAssertionOperator",
    "SyntheticsAssertionTarget",
    "SyntheticsAssertionTargetValue",
    "SyntheticsAssertionTimingsScope",
    "SyntheticsAssertionType",
    "SyntheticsAssertionXPathOperator",
    "SyntheticsAssertionXPathTarget",
    "SyntheticsAssertionXPathTargetTarget",
    "SyntheticsBasicAuth",
    "SyntheticsBasicAuthDigest",
    "SyntheticsBasicAuthDigestType",
    "SyntheticsBasicAuthJWT",
    "SyntheticsBasicAuthJWTAddClaims",
    "SyntheticsBasicAuthJWTAlgorithm",
    "SyntheticsBasicAuthJWTType",
    "SyntheticsBasicAuthNTLM",
    "SyntheticsBasicAuthNTLMType",
    "SyntheticsBasicAuthOauthClient",
    "SyntheticsBasicAuthOauthClientType",
    "SyntheticsBasicAuthOauthROP",
    "SyntheticsBasicAuthOauthROPType",
    "SyntheticsBasicAuthOauthTokenApiAuthentication",
    "SyntheticsBasicAuthSigv4",
    "SyntheticsBasicAuthSigv4Type",
    "SyntheticsBasicAuthWeb",
    "SyntheticsBasicAuthWebType",
    "SyntheticsBatchDetails",
    "SyntheticsBatchDetailsData",
    "SyntheticsBatchResult",
    "SyntheticsBatchStatus",
    "SyntheticsBrowserError",
    "SyntheticsBrowserErrorType",
    "SyntheticsBrowserTest",
    "SyntheticsBrowserTestConfig",
    "SyntheticsBrowserTestFailureCode",
    "SyntheticsBrowserTestResultData",
    "SyntheticsBrowserTestResultFailure",
    "SyntheticsBrowserTestResultFull",
    "SyntheticsBrowserTestResultFullCheck",
    "SyntheticsBrowserTestResultShort",
    "SyntheticsBrowserTestResultShortResult",
    "SyntheticsBrowserTestRumSettings",
    "SyntheticsBrowserTestType",
    "SyntheticsBrowserVariable",
    "SyntheticsBrowserVariableType",
    "SyntheticsCIBatchMetadata",
    "SyntheticsCIBatchMetadataCI",
    "SyntheticsCIBatchMetadataGit",
    "SyntheticsCIBatchMetadataPipeline",
    "SyntheticsCIBatchMetadataProvider",
    "SyntheticsCITest",
    "SyntheticsCITestBody",
    "SyntheticsCheckType",
    "SyntheticsConfigVariable",
    "SyntheticsConfigVariableType",
    "SyntheticsCoreWebVitals",
    "SyntheticsDeleteTestsPayload",
    "SyntheticsDeleteTestsResponse",
    "SyntheticsDeletedTest",
    "SyntheticsDevice",
    "SyntheticsFetchUptimesPayload",
    "SyntheticsGetAPITestLatestResultsResponse",
    "SyntheticsGetBrowserTestLatestResultsResponse",
    "SyntheticsGlobalVariable",
    "SyntheticsGlobalVariableAttributes",
    "SyntheticsGlobalVariableOptions",
    "SyntheticsGlobalVariableParseTestOptions",
    "SyntheticsGlobalVariableParseTestOptionsType",
    "SyntheticsGlobalVariableParserType",
    "SyntheticsGlobalVariableRequest",
    "SyntheticsGlobalVariableTOTPParameters",
    "SyntheticsGlobalVariableValue",
    "SyntheticsListGlobalVariablesResponse",
    "SyntheticsListTestsResponse",
    "SyntheticsLocalVariableParsingOptionsType",
    "SyntheticsLocation",
    "SyntheticsLocations",
    "SyntheticsMCPProtocolVersion",
    "SyntheticsMCPServerCapability",
    "SyntheticsMobileStep",
    "SyntheticsMobileStepParams",
    "SyntheticsMobileStepParamsDirection",
    "SyntheticsMobileStepParamsElement",
    "SyntheticsMobileStepParamsElementContextType",
    "SyntheticsMobileStepParamsElementRelativePosition",
    "SyntheticsMobileStepParamsElementUserLocator",
    "SyntheticsMobileStepParamsElementUserLocatorValuesItems",
    "SyntheticsMobileStepParamsElementUserLocatorValuesItemsType",
    "SyntheticsMobileStepParamsPositionsItems",
    "SyntheticsMobileStepParamsValue",
    "SyntheticsMobileStepParamsVariable",
    "SyntheticsMobileStepType",
    "SyntheticsMobileTest",
    "SyntheticsMobileTestConfig",
    "SyntheticsMobileTestInitialApplicationArguments",
    "SyntheticsMobileTestOptions",
    "SyntheticsMobileTestType",
    "SyntheticsMobileTestsMobileApplication",
    "SyntheticsMobileTestsMobileApplicationReferenceType",
    "SyntheticsParsingOptions",
    "SyntheticsPatchTestBody",
    "SyntheticsPatchTestOperation",
    "SyntheticsPatchTestOperationName",
    "SyntheticsPlayingTab",
    "SyntheticsPrivateLocation",
    "SyntheticsPrivateLocationCreationResponse",
    "SyntheticsPrivateLocationCreationResponseResultEncryption",
    "SyntheticsPrivateLocationMetadata",
    "SyntheticsPrivateLocationSecrets",
    "SyntheticsPrivateLocationSecretsAuthentication",
    "SyntheticsPrivateLocationSecretsConfigDecryption",
    "SyntheticsRestrictedRoles",
    "SyntheticsSSLCertificate",
    "SyntheticsSSLCertificateIssuer",
    "SyntheticsSSLCertificateSubject",
    "SyntheticsStep",
    "SyntheticsStepDetail",
    "SyntheticsStepDetailWarning",
    "SyntheticsStepType",
    "SyntheticsTestCallType",
    "SyntheticsTestCiOptions",
    "SyntheticsTestConfig",
    "SyntheticsTestDetails",
    "SyntheticsTestDetailsSubType",
    "SyntheticsTestDetailsType",
    "SyntheticsTestDetailsWithoutSteps",
    "SyntheticsTestExecutionRule",
    "SyntheticsTestHeaders",
    "SyntheticsTestMetadata",
    "SyntheticsTestMonitorStatus",
    "SyntheticsTestOptions",
    "SyntheticsTestOptionsHTTPVersion",
    "SyntheticsTestOptionsMonitorOptions",
    "SyntheticsTestOptionsMonitorOptionsNotificationPresetName",
    "SyntheticsTestOptionsRetry",
    "SyntheticsTestOptionsScheduling",
    "SyntheticsTestOptionsSchedulingTimeframe",
    "SyntheticsTestPauseStatus",
    "SyntheticsTestProcessStatus",
    "SyntheticsTestRequest",
    "SyntheticsTestRequestBodyFile",
    "SyntheticsTestRequestBodyType",
    "SyntheticsTestRequestCertificate",
    "SyntheticsTestRequestCertificateItem",
    "SyntheticsTestRequestDNSServerPort",
    "SyntheticsTestRequestPort",
    "SyntheticsTestRequestProxy",
    "SyntheticsTestRestrictionPolicyBinding",
    "SyntheticsTestRestrictionPolicyBindingRelation",
    "SyntheticsTestUptime",
    "SyntheticsTiming",
    "SyntheticsTriggerBody",
    "SyntheticsTriggerCITestLocation",
    "SyntheticsTriggerCITestRunResult",
    "SyntheticsTriggerCITestsResponse",
    "SyntheticsTriggerTest",
    "SyntheticsUpdateTestPauseStatusPayload",
    "SyntheticsUptime",
    "SyntheticsVariableParser",
    "SyntheticsWarningType",
]
