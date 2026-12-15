# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

import collections
from typing import Any, Dict, List, Union

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_core.model_utils import (
    datetime,
    set_attribute_from_path,
    get_attribute_from_path,
    file_type,
    UnsetType,
    unset,
    UUID,
)
from datadog_api_client_security_detection.v2.model.search_remediation_groups_response import (
    SearchRemediationGroupsResponse,
)
from datadog_api_client_security_detection.v2.model.remediation_group_finding_type import RemediationGroupFindingType
from datadog_api_client_security_detection.v2.model.remediation_group_status import RemediationGroupStatus
from datadog_api_client_security_detection.v2.model.remediation_group_include import RemediationGroupInclude
from datadog_api_client_security_detection.v2.model.remediation_group_data import RemediationGroupData
from datadog_api_client_security_detection.v2.model.get_remediation_group_response import GetRemediationGroupResponse
from datadog_api_client_security_detection.v2.model.io_c_explorer_list_response import IoCExplorerListResponse
from datadog_api_client_security_detection.v2.model.io_c_triage_state import IoCTriageState
from datadog_api_client_security_detection.v2.model.get_io_c_indicator_response import GetIoCIndicatorResponse
from datadog_api_client_security_detection.v2.model.io_c_triage_write_response import IoCTriageWriteResponse
from datadog_api_client_security_detection.v2.model.io_c_triage_write_request import IoCTriageWriteRequest
from datadog_api_client_security_detection.v2.model.notification_rules_list_response import (
    NotificationRulesListResponse,
)
from datadog_api_client_security_detection.v2.model.notification_rule_response import NotificationRuleResponse
from datadog_api_client_security_detection.v2.model.create_notification_rule_parameters import (
    CreateNotificationRuleParameters,
)
from datadog_api_client_security_detection.v2.model.patch_notification_rule_parameters import (
    PatchNotificationRuleParameters,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migrations_list_response import (
    SecurityMonitoringBatchMigrationsListResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_response import (
    SecurityMonitoringBatchMigrationResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_create_request import (
    SecurityMonitoringBatchMigrationCreateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_update_request import (
    SecurityMonitoringBatchMigrationUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_publish_response import (
    SecurityMonitoringBatchMigrationPublishResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_publish_request import (
    SecurityMonitoringBatchMigrationPublishRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resources_delete_request import (
    SecurityMonitoringBatchMigrationResourcesDeleteRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resources_list_response import (
    SecurityMonitoringBatchMigrationResourcesListResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resources_create_response import (
    SecurityMonitoringBatchMigrationResourcesCreateResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resources_create_request import (
    SecurityMonitoringBatchMigrationResourcesCreateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resource_response import (
    SecurityMonitoringBatchMigrationResourceResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resource_update_request import (
    SecurityMonitoringBatchMigrationResourceUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_critical_assets_response import (
    SecurityMonitoringCriticalAssetsResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_critical_asset_response import (
    SecurityMonitoringCriticalAssetResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_critical_asset_create_request import (
    SecurityMonitoringCriticalAssetCreateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_critical_asset_update_request import (
    SecurityMonitoringCriticalAssetUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_integration_configs_response import (
    SecurityMonitoringIntegrationConfigsResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_integration_type import (
    SecurityMonitoringIntegrationType,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_integration_config_response import (
    SecurityMonitoringIntegrationConfigResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_integration_config_create_request import (
    SecurityMonitoringIntegrationConfigCreateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_aws_identity_center_aws_accounts_response import (
    SecurityMonitoringAWSIdentityCenterAWSAccountsResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_entra_id_azure_app_registrations_response import (
    SecurityMonitoringEntraIdAzureAppRegistrationsResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_integration_credentials_validate_request import (
    SecurityMonitoringIntegrationCredentialsValidateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_integration_config_update_request import (
    SecurityMonitoringIntegrationConfigUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_integration_activate_request import (
    SecurityMonitoringIntegrationActivateRequest,
)
from datadog_api_client_security_detection.v2.model.notification_rule_preview_response import (
    NotificationRulePreviewResponse,
)
from datadog_api_client_security_detection.v2.model.security_filters_response import SecurityFiltersResponse
from datadog_api_client_security_detection.v2.model.security_filter_response import SecurityFilterResponse
from datadog_api_client_security_detection.v2.model.security_filter_create_request import SecurityFilterCreateRequest
from datadog_api_client_security_detection.v2.model.security_filter_versions_response import (
    SecurityFilterVersionsResponse,
)
from datadog_api_client_security_detection.v2.model.security_filter_update_request import SecurityFilterUpdateRequest
from datadog_api_client_security_detection.v2.model.security_monitoring_paginated_suppressions_response import (
    SecurityMonitoringPaginatedSuppressionsResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_suppression_sort import (
    SecurityMonitoringSuppressionSort,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_suppression_response import (
    SecurityMonitoringSuppressionResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_suppression_create_request import (
    SecurityMonitoringSuppressionCreateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_suppressions_response import (
    SecurityMonitoringSuppressionsResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_create_payload import (
    SecurityMonitoringRuleCreatePayload,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_standard_rule_create_payload import (
    SecurityMonitoringStandardRuleCreatePayload,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signal_rule_create_payload import (
    SecurityMonitoringSignalRuleCreatePayload,
)
from datadog_api_client_security_detection.v2.model.cloud_configuration_rule_create_payload import (
    CloudConfigurationRuleCreatePayload,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_suppression_update_request import (
    SecurityMonitoringSuppressionUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.get_suppression_version_history_response import (
    GetSuppressionVersionHistoryResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_content_pack_states_response import (
    SecurityMonitoringContentPackStatesResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_datasets_list_response import (
    SecurityMonitoringDatasetsListResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_dataset_create_response import (
    SecurityMonitoringDatasetCreateResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_dataset_create_request import (
    SecurityMonitoringDatasetCreateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_dataset_dependencies_response import (
    SecurityMonitoringDatasetDependenciesResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_dataset_dependencies_request import (
    SecurityMonitoringDatasetDependenciesRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_dataset_response import (
    SecurityMonitoringDatasetResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_dataset_update_request import (
    SecurityMonitoringDatasetUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_dataset_version_history_response import (
    SecurityMonitoringDatasetVersionHistoryResponse,
)
from datadog_api_client_security_detection.v2.model.entity_context_response import EntityContextResponse
from datadog_api_client_security_detection.v2.model.entity_context_entity_type import EntityContextEntityType
from datadog_api_client_security_detection.v2.model.recently_updated_entities_response import (
    RecentlyUpdatedEntitiesResponse,
)
from datadog_api_client_security_detection.v2.model.entity_context_revisions_mode import EntityContextRevisionsMode
from datadog_api_client_security_detection.v2.model.single_entity_context_response import SingleEntityContextResponse
from datadog_api_client_security_detection.v2.model.matching_signals_response import MatchingSignalsResponse
from datadog_api_client_security_detection.v2.model.security_monitoring_list_rules_response import (
    SecurityMonitoringListRulesResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_sort import SecurityMonitoringRuleSort
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_response import (
    SecurityMonitoringRuleResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_bulk_delete_response import (
    SecurityMonitoringRuleBulkDeleteResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_bulk_delete_payload import (
    SecurityMonitoringRuleBulkDeletePayload,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_bulk_export_payload import (
    SecurityMonitoringRuleBulkExportPayload,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_convert_response import (
    SecurityMonitoringRuleConvertResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_convert_payload import (
    SecurityMonitoringRuleConvertPayload,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_standard_rule_payload import (
    SecurityMonitoringStandardRulePayload,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signal_rule_payload import (
    SecurityMonitoringSignalRulePayload,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_convert_bulk_payload import (
    SecurityMonitoringRuleConvertBulkPayload,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_proposal_start_response import (
    SecurityMonitoringRuleProposalStartResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_proposal_start_request import (
    SecurityMonitoringRuleProposalStartRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_proposal_response import (
    SecurityMonitoringRuleProposalResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_test_response import (
    SecurityMonitoringRuleTestResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_test_request import (
    SecurityMonitoringRuleTestRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_validate_payload import (
    SecurityMonitoringRuleValidatePayload,
)
from datadog_api_client_security_detection.v2.model.cloud_configuration_rule_payload import (
    CloudConfigurationRulePayload,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_rule_update_payload import (
    SecurityMonitoringRuleUpdatePayload,
)
from datadog_api_client_security_detection.v2.model.get_rule_version_history_response import (
    GetRuleVersionHistoryResponse,
)
from datadog_api_client_security_detection.v2.model.sample_log_generation_subscriptions_response import (
    SampleLogGenerationSubscriptionsResponse,
)
from datadog_api_client_security_detection.v2.model.sample_log_generation_subscriptions_status_filter import (
    SampleLogGenerationSubscriptionsStatusFilter,
)
from datadog_api_client_security_detection.v2.model.sample_log_generation_subscription_response import (
    SampleLogGenerationSubscriptionResponse,
)
from datadog_api_client_security_detection.v2.model.sample_log_generation_subscription_create_request import (
    SampleLogGenerationSubscriptionCreateRequest,
)
from datadog_api_client_security_detection.v2.model.sample_log_generation_bulk_subscription_response import (
    SampleLogGenerationBulkSubscriptionResponse,
)
from datadog_api_client_security_detection.v2.model.sample_log_generation_bulk_subscription_request import (
    SampleLogGenerationBulkSubscriptionRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signals_list_response import (
    SecurityMonitoringSignalsListResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signals_sort import (
    SecurityMonitoringSignalsSort,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signal import SecurityMonitoringSignal
from datadog_api_client_security_detection.v2.model.security_monitoring_signals_bulk_triage_update_response import (
    SecurityMonitoringSignalsBulkTriageUpdateResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signals_bulk_assignee_update_request import (
    SecurityMonitoringSignalsBulkAssigneeUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signals_bulk_state_update_request import (
    SecurityMonitoringSignalsBulkStateUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signals_bulk_update_request import (
    SecurityMonitoringSignalsBulkUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signal_list_request import (
    SecurityMonitoringSignalListRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signal_response import (
    SecurityMonitoringSignalResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signal_triage_update_response import (
    SecurityMonitoringSignalTriageUpdateResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signal_assignee_update_request import (
    SecurityMonitoringSignalAssigneeUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.signal_entities_response import SignalEntitiesResponse
from datadog_api_client_security_detection.v2.model.security_monitoring_signal_incidents_update_request import (
    SecurityMonitoringSignalIncidentsUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signal_suggested_actions_response import (
    SecurityMonitoringSignalSuggestedActionsResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signal_state_update_request import (
    SecurityMonitoringSignalStateUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_signal_update_request import (
    SecurityMonitoringSignalUpdateRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_terraform_resource_type import (
    SecurityMonitoringTerraformResourceType,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_terraform_bulk_export_request import (
    SecurityMonitoringTerraformBulkExportRequest,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_terraform_export_response import (
    SecurityMonitoringTerraformExportResponse,
)
from datadog_api_client_security_detection.v2.model.security_monitoring_terraform_convert_request import (
    SecurityMonitoringTerraformConvertRequest,
)
from datadog_api_client_security_detection.v2.model.list_historical_jobs_response import ListHistoricalJobsResponse
from datadog_api_client_security_detection.v2.model.job_create_response import JobCreateResponse
from datadog_api_client_security_detection.v2.model.run_historical_job_request import RunHistoricalJobRequest
from datadog_api_client_security_detection.v2.model.convert_job_results_to_signals_request import (
    ConvertJobResultsToSignalsRequest,
)
from datadog_api_client_security_detection.v2.model.historical_job_response import HistoricalJobResponse
from datadog_api_client_security_detection.version import __version__

_USER_AGENT = package_user_agent("security-detection", __version__)


class SecurityMonitoringApi:
    """
    Create and manage your security rules, signals, filters, and more. See the `Datadog Security page <https://docs.datadoghq.com/security/>`_ for more information.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._activate_content_pack_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/content_packs/{content_pack_id}/activate",
                "operation_id": "activate_content_pack",
                "http_method": "PUT",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "content_pack_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "content_pack_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._activate_integration_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringIntegrationConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/integration_config/{integration_type}/activate",
                "operation_id": "activate_integration",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "integration_type": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "integration_type",
                    "location": "path",
                },
                "body": {
                    "openapi_types": (SecurityMonitoringIntegrationActivateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._batch_get_security_monitoring_dataset_dependencies_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringDatasetDependenciesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/datasets/dependencies",
                "operation_id": "batch_get_security_monitoring_dataset_dependencies",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringDatasetDependenciesRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._bulk_convert_existing_security_monitoring_rules_endpoint = _Endpoint(
            settings={
                "response_type": (file_type,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/convert/bulk",
                "operation_id": "bulk_convert_existing_security_monitoring_rules",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleConvertBulkPayload,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/zip", "application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._bulk_create_sample_log_generation_subscriptions_endpoint = _Endpoint(
            settings={
                "response_type": (SampleLogGenerationBulkSubscriptionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/sample_log_generation/subscriptions/bulk",
                "operation_id": "bulk_create_sample_log_generation_subscriptions",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SampleLogGenerationBulkSubscriptionRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._bulk_delete_security_monitoring_rules_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleBulkDeleteResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/bulk_delete",
                "operation_id": "bulk_delete_security_monitoring_rules",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleBulkDeletePayload,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._bulk_edit_security_monitoring_signals_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalsBulkTriageUpdateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/bulk/update",
                "operation_id": "bulk_edit_security_monitoring_signals",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringSignalsBulkUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._bulk_edit_security_monitoring_signals_assignee_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalsBulkTriageUpdateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/bulk/assignee",
                "operation_id": "bulk_edit_security_monitoring_signals_assignee",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringSignalsBulkAssigneeUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._bulk_edit_security_monitoring_signals_state_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalsBulkTriageUpdateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/bulk/state",
                "operation_id": "bulk_edit_security_monitoring_signals_state",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringSignalsBulkStateUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._bulk_export_security_monitoring_rules_endpoint = _Endpoint(
            settings={
                "response_type": (file_type,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/bulk_export",
                "operation_id": "bulk_export_security_monitoring_rules",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleBulkExportPayload,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/zip", "application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._bulk_export_security_monitoring_terraform_resources_endpoint = _Endpoint(
            settings={
                "response_type": (file_type,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/terraform/{resource_type}/bulk",
                "operation_id": "bulk_export_security_monitoring_terraform_resources",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "resource_type": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringTerraformResourceType,),
                    "attribute": "resource_type",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringTerraformBulkExportRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/zip", "application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._cancel_historical_job_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/siem-historical-detections/jobs/{job_id}/cancel",
                "operation_id": "cancel_historical_job",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "job_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "job_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._cancel_security_monitoring_batch_migration_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/batch-migrations/{batch_id}/cancel",
                "operation_id": "cancel_security_monitoring_batch_migration",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "batch_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "batch_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._convert_existing_security_monitoring_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleConvertResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/{rule_id}/convert",
                "operation_id": "convert_existing_security_monitoring_rule",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._convert_job_result_to_signal_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/siem-historical-detections/jobs/signal_convert",
                "operation_id": "convert_job_result_to_signal",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ConvertJobResultsToSignalsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._convert_security_monitoring_rule_from_json_to_terraform_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleConvertResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/convert",
                "operation_id": "convert_security_monitoring_rule_from_json_to_terraform",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleConvertPayload,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._convert_security_monitoring_terraform_resource_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringTerraformExportResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/terraform/{resource_type}/convert",
                "operation_id": "convert_security_monitoring_terraform_resource",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "resource_type": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringTerraformResourceType,),
                    "attribute": "resource_type",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringTerraformConvertRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_io_c_triage_state_endpoint = _Endpoint(
            settings={
                "response_type": (IoCTriageWriteResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/siem/ioc-explorer/triage",
                "operation_id": "create_io_c_triage_state",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (IoCTriageWriteRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_sample_log_generation_subscription_endpoint = _Endpoint(
            settings={
                "response_type": (SampleLogGenerationSubscriptionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/sample_log_generation/subscriptions",
                "operation_id": "create_sample_log_generation_subscription",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SampleLogGenerationSubscriptionCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_filter_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/security_filters",
                "operation_id": "create_security_filter",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityFilterCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_monitoring_batch_migration_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringBatchMigrationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/batch-migrations",
                "operation_id": "create_security_monitoring_batch_migration",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringBatchMigrationCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_monitoring_batch_migration_resources_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringBatchMigrationResourcesCreateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/batch-migrations/{batch_id}/resources",
                "operation_id": "create_security_monitoring_batch_migration_resources",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "batch_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "batch_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringBatchMigrationResourcesCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_monitoring_critical_asset_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringCriticalAssetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/critical_assets",
                "operation_id": "create_security_monitoring_critical_asset",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringCriticalAssetCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_monitoring_dataset_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringDatasetCreateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/datasets",
                "operation_id": "create_security_monitoring_dataset",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringDatasetCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_monitoring_integration_config_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringIntegrationConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/integration_config",
                "operation_id": "create_security_monitoring_integration_config",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringIntegrationConfigCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_monitoring_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules",
                "operation_id": "create_security_monitoring_rule",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleCreatePayload,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_monitoring_suppression_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSuppressionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/suppressions",
                "operation_id": "create_security_monitoring_suppression",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringSuppressionCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_signal_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (NotificationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/signals/notification_rules",
                "operation_id": "create_signal_notification_rule",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateNotificationRuleParameters,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_vulnerability_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (NotificationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/vulnerabilities/notification_rules",
                "operation_id": "create_vulnerability_notification_rule",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateNotificationRuleParameters,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._deactivate_content_pack_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/content_packs/{content_pack_id}/deactivate",
                "operation_id": "deactivate_content_pack",
                "http_method": "PUT",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "content_pack_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "content_pack_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._deactivate_integration_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringIntegrationConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/integration_config/{integration_type}/deactivate",
                "operation_id": "deactivate_integration",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "integration_type": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "integration_type",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._delete_historical_job_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/siem-historical-detections/jobs/{job_id}",
                "operation_id": "delete_historical_job",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "job_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "job_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_sample_log_generation_subscription_endpoint = _Endpoint(
            settings={
                "response_type": (SampleLogGenerationSubscriptionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/sample_log_generation/subscriptions/{content_pack_id}",
                "operation_id": "delete_sample_log_generation_subscription",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "content_pack_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "content_pack_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._delete_security_filter_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/security_filters/{security_filter_id}",
                "operation_id": "delete_security_filter",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "security_filter_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "security_filter_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_monitoring_batch_migration_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/batch-migrations/{batch_id}",
                "operation_id": "delete_security_monitoring_batch_migration",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "batch_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "batch_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_monitoring_batch_migration_resources_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/batch-migrations/{batch_id}/resources",
                "operation_id": "delete_security_monitoring_batch_migration_resources",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "batch_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "batch_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringBatchMigrationResourcesDeleteRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_security_monitoring_critical_asset_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/critical_assets/{critical_asset_id}",
                "operation_id": "delete_security_monitoring_critical_asset",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "critical_asset_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "critical_asset_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_monitoring_dataset_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/datasets/{dataset_id}",
                "operation_id": "delete_security_monitoring_dataset",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "dataset_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "dataset_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_monitoring_integration_config_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/integration_config/{integration_config_id}",
                "operation_id": "delete_security_monitoring_integration_config",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "integration_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "integration_config_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_monitoring_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/{rule_id}",
                "operation_id": "delete_security_monitoring_rule",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_monitoring_suppression_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/suppressions/{suppression_id}",
                "operation_id": "delete_security_monitoring_suppression",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "suppression_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "suppression_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_signal_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/signals/notification_rules/{id}",
                "operation_id": "delete_signal_notification_rule",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_vulnerability_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/vulnerabilities/notification_rules/{id}",
                "operation_id": "delete_vulnerability_notification_rule",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._edit_security_monitoring_signal_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalTriageUpdateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/{signal_id}/update",
                "operation_id": "edit_security_monitoring_signal",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "signal_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "signal_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringSignalUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._edit_security_monitoring_signal_assignee_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalTriageUpdateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/{signal_id}/assignee",
                "operation_id": "edit_security_monitoring_signal_assignee",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "signal_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "signal_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringSignalAssigneeUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._edit_security_monitoring_signal_incidents_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalTriageUpdateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/{signal_id}/incidents",
                "operation_id": "edit_security_monitoring_signal_incidents",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "signal_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "signal_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringSignalIncidentsUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._edit_security_monitoring_signal_state_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalTriageUpdateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/{signal_id}/state",
                "operation_id": "edit_security_monitoring_signal_state",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "signal_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "signal_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringSignalStateUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._export_security_monitoring_terraform_resource_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringTerraformExportResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/terraform/{resource_type}/{resource_id}",
                "operation_id": "export_security_monitoring_terraform_resource",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "resource_type": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringTerraformResourceType,),
                    "attribute": "resource_type",
                    "location": "path",
                },
                "resource_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "resource_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_aws_identity_center_aws_accounts_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringAWSIdentityCenterAWSAccountsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/integration_config/aws_identity_center/aws_accounts",
                "operation_id": "get_aws_identity_center_aws_accounts",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_content_packs_states_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringContentPackStatesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/content_packs/states",
                "operation_id": "get_content_packs_states",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_critical_assets_affecting_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringCriticalAssetsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/critical_assets/rules/{rule_id}",
                "operation_id": "get_critical_assets_affecting_rule",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_entity_context_endpoint = _Endpoint(
            settings={
                "response_type": (EntityContextResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/entity_context",
                "operation_id": "get_entity_context",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "query": {
                    "openapi_types": (str,),
                    "attribute": "query",
                    "location": "query",
                },
                "entity_type": {
                    "openapi_types": (EntityContextEntityType,),
                    "attribute": "entity_type",
                    "location": "query",
                },
                "_from": {
                    "openapi_types": (str,),
                    "attribute": "from",
                    "location": "query",
                },
                "to": {
                    "openapi_types": (str,),
                    "attribute": "to",
                    "location": "query",
                },
                "as_of": {
                    "openapi_types": (str,),
                    "attribute": "as_of",
                    "location": "query",
                },
                "limit": {
                    "openapi_types": (int,),
                    "attribute": "limit",
                    "location": "query",
                },
                "page_token": {
                    "openapi_types": (str,),
                    "attribute": "page_token",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_entity_context_recently_updated_endpoint = _Endpoint(
            settings={
                "response_type": (RecentlyUpdatedEntitiesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/entity_context/recently_updated",
                "operation_id": "get_entity_context_recently_updated",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "query": {
                    "openapi_types": (str,),
                    "attribute": "query",
                    "location": "query",
                },
                "entity_type": {
                    "openapi_types": (EntityContextEntityType,),
                    "attribute": "entity_type",
                    "location": "query",
                },
                "_from": {
                    "openapi_types": (str,),
                    "attribute": "from",
                    "location": "query",
                },
                "to": {
                    "openapi_types": (str,),
                    "attribute": "to",
                    "location": "query",
                },
                "limit": {
                    "validation": {
                        "inclusive_maximum": 100,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "limit",
                    "location": "query",
                },
                "revisions": {
                    "openapi_types": (EntityContextRevisionsMode,),
                    "attribute": "revisions",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_entra_id_azure_app_registrations_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringEntraIdAzureAppRegistrationsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/integration_config/entra_id/azure_app_registrations",
                "operation_id": "get_entra_id_azure_app_registrations",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_historical_job_endpoint = _Endpoint(
            settings={
                "response_type": (HistoricalJobResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/siem-historical-detections/jobs/{job_id}",
                "operation_id": "get_historical_job",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "job_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "job_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_indicator_of_compromise_endpoint = _Endpoint(
            settings={
                "response_type": (GetIoCIndicatorResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/siem/ioc-explorer/indicator",
                "operation_id": "get_indicator_of_compromise",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "indicator": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "indicator",
                    "location": "query",
                },
                "ocsf": {
                    "openapi_types": (bool,),
                    "attribute": "ocsf",
                    "location": "query",
                },
                "include_triage_history": {
                    "openapi_types": (bool,),
                    "attribute": "include_triage_history",
                    "location": "query",
                },
                "triage_history_limit": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "triage_history_limit",
                    "location": "query",
                },
                "triage_history_offset": {
                    "validation": {
                        "inclusive_maximum": 2147483647,
                    },
                    "openapi_types": (int,),
                    "attribute": "triage_history_offset",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_investigation_log_queries_matching_signal_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalSuggestedActionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/{signal_id}/investigation_queries",
                "operation_id": "get_investigation_log_queries_matching_signal",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "signal_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "signal_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_matching_signals_endpoint = _Endpoint(
            settings={
                "response_type": (MatchingSignalsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/events/{event_id}/matching_signals",
                "operation_id": "get_matching_signals",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "event_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "event_id",
                    "location": "path",
                },
                "track": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "track",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_remediation_group_endpoint = _Endpoint(
            settings={
                "response_type": (GetRemediationGroupResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/remediation_groups/{remediation_group_id}",
                "operation_id": "get_remediation_group",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "remediation_group_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "remediation_group_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_rule_version_history_endpoint = _Endpoint(
            settings={
                "response_type": (GetRuleVersionHistoryResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/{rule_id}/version_history",
                "operation_id": "get_rule_version_history",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_filter_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/security_filters/{security_filter_id}",
                "operation_id": "get_security_filter",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "security_filter_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "security_filter_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_monitoring_critical_asset_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringCriticalAssetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/critical_assets/{critical_asset_id}",
                "operation_id": "get_security_monitoring_critical_asset",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "critical_asset_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "critical_asset_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_monitoring_dataset_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringDatasetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/datasets/{dataset_id}",
                "operation_id": "get_security_monitoring_dataset",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "dataset_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "dataset_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_monitoring_dataset_by_version_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringDatasetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/datasets/{dataset_id}/version/{version}",
                "operation_id": "get_security_monitoring_dataset_by_version",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "dataset_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "dataset_id",
                    "location": "path",
                },
                "version": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "version",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_monitoring_dataset_version_history_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringDatasetVersionHistoryResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/datasets/{dataset_id}/version_history",
                "operation_id": "get_security_monitoring_dataset_version_history",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "dataset_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "dataset_id",
                    "location": "path",
                },
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_monitoring_histsignal_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/siem-historical-detections/histsignals/{histsignal_id}",
                "operation_id": "get_security_monitoring_histsignal",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "histsignal_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "histsignal_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_monitoring_histsignals_by_job_id_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalsListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/siem-historical-detections/jobs/{job_id}/histsignals",
                "operation_id": "get_security_monitoring_histsignals_by_job_id",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "job_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "job_id",
                    "location": "path",
                },
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "filter_from": {
                    "openapi_types": (datetime,),
                    "attribute": "filter[from]",
                    "location": "query",
                },
                "filter_to": {
                    "openapi_types": (datetime,),
                    "attribute": "filter[to]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (SecurityMonitoringSignalsSort,),
                    "attribute": "sort",
                    "location": "query",
                },
                "page_cursor": {
                    "openapi_types": (str,),
                    "attribute": "page[cursor]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 1000,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_monitoring_integration_config_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringIntegrationConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/integration_config/{integration_config_id}",
                "operation_id": "get_security_monitoring_integration_config",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "integration_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "integration_config_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_monitoring_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/{rule_id}",
                "operation_id": "get_security_monitoring_rule",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_monitoring_rule_proposal_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleProposalResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/proposals/{proposal_id}",
                "operation_id": "get_security_monitoring_rule_proposal",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "proposal_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "proposal_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_monitoring_signal_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/{signal_id}",
                "operation_id": "get_security_monitoring_signal",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "signal_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "signal_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_monitoring_suppression_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSuppressionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/suppressions/{suppression_id}",
                "operation_id": "get_security_monitoring_suppression",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "suppression_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "suppression_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_signal_entities_endpoint = _Endpoint(
            settings={
                "response_type": (SignalEntitiesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/{signal_id}/entities",
                "operation_id": "get_signal_entities",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "signal_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "signal_id",
                    "location": "path",
                },
                "limit": {
                    "validation": {
                        "inclusive_maximum": 1000,
                    },
                    "openapi_types": (int,),
                    "attribute": "limit",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_signal_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (NotificationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/signals/notification_rules/{id}",
                "operation_id": "get_signal_notification_rule",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_signal_notification_rules_endpoint = _Endpoint(
            settings={
                "response_type": (NotificationRulesListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/signals/notification_rules",
                "operation_id": "get_signal_notification_rules",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_single_entity_context_endpoint = _Endpoint(
            settings={
                "response_type": (SingleEntityContextResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/entity_context/{id}",
                "operation_id": "get_single_entity_context",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
                "entity_type": {
                    "openapi_types": (EntityContextEntityType,),
                    "attribute": "entity_type",
                    "location": "query",
                },
                "_from": {
                    "openapi_types": (str,),
                    "attribute": "from",
                    "location": "query",
                },
                "to": {
                    "openapi_types": (str,),
                    "attribute": "to",
                    "location": "query",
                },
                "as_of": {
                    "openapi_types": (str,),
                    "attribute": "as_of",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_suggested_actions_matching_signal_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalSuggestedActionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/{signal_id}/suggested_actions",
                "operation_id": "get_suggested_actions_matching_signal",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "signal_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "signal_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_suppressions_affecting_future_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSuppressionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/suppressions/rules",
                "operation_id": "get_suppressions_affecting_future_rule",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleCreatePayload,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._get_suppressions_affecting_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSuppressionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/suppressions/rules/{rule_id}",
                "operation_id": "get_suppressions_affecting_rule",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_suppression_version_history_endpoint = _Endpoint(
            settings={
                "response_type": (GetSuppressionVersionHistoryResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/suppressions/{suppression_id}/version_history",
                "operation_id": "get_suppression_version_history",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "suppression_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "suppression_id",
                    "location": "path",
                },
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_vulnerability_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (NotificationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/vulnerabilities/notification_rules/{id}",
                "operation_id": "get_vulnerability_notification_rule",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_vulnerability_notification_rules_endpoint = _Endpoint(
            settings={
                "response_type": (NotificationRulesListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/vulnerabilities/notification_rules",
                "operation_id": "get_vulnerability_notification_rules",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_historical_jobs_endpoint = _Endpoint(
            settings={
                "response_type": (ListHistoricalJobsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/siem-historical-detections/jobs",
                "operation_id": "list_historical_jobs",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
                    "location": "query",
                },
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_indicators_of_compromise_endpoint = _Endpoint(
            settings={
                "response_type": (IoCExplorerListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/siem/ioc-explorer",
                "operation_id": "list_indicators_of_compromise",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "limit": {
                    "validation": {
                        "inclusive_maximum": 2147483647,
                    },
                    "openapi_types": (int,),
                    "attribute": "limit",
                    "location": "query",
                },
                "offset": {
                    "validation": {
                        "inclusive_maximum": 2147483647,
                    },
                    "openapi_types": (int,),
                    "attribute": "offset",
                    "location": "query",
                },
                "query": {
                    "openapi_types": (str,),
                    "attribute": "query",
                    "location": "query",
                },
                "sort_column": {
                    "openapi_types": (str,),
                    "attribute": "sort[column]",
                    "location": "query",
                },
                "sort_order": {
                    "openapi_types": (str,),
                    "attribute": "sort[order]",
                    "location": "query",
                },
                "ocsf": {
                    "openapi_types": (bool,),
                    "attribute": "ocsf",
                    "location": "query",
                },
                "worked_by": {
                    "openapi_types": (str,),
                    "attribute": "worked_by",
                    "location": "query",
                },
                "triage_state": {
                    "openapi_types": (IoCTriageState,),
                    "attribute": "triage_state",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_sample_log_generation_subscriptions_endpoint = _Endpoint(
            settings={
                "response_type": (SampleLogGenerationSubscriptionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/sample_log_generation/subscriptions",
                "operation_id": "list_sample_log_generation_subscriptions",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "status": {
                    "openapi_types": (SampleLogGenerationSubscriptionsStatusFilter,),
                    "attribute": "status",
                    "location": "query",
                },
                "start_timestamp": {
                    "openapi_types": (datetime,),
                    "attribute": "start_timestamp",
                    "location": "query",
                },
                "end_timestamp": {
                    "openapi_types": (datetime,),
                    "attribute": "end_timestamp",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_filters_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityFiltersResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/security_filters",
                "operation_id": "list_security_filters",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_filter_versions_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityFilterVersionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/security_filters/versions",
                "operation_id": "list_security_filter_versions",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_monitoring_batch_migration_resources_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringBatchMigrationResourcesListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/batch-migrations/{batch_id}/resources",
                "operation_id": "list_security_monitoring_batch_migration_resources",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "batch_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "batch_id",
                    "location": "path",
                },
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 500,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "validation": {
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_monitoring_batch_migrations_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringBatchMigrationsListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/batch-migrations",
                "operation_id": "list_security_monitoring_batch_migrations",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 500,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "validation": {
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_monitoring_critical_assets_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringCriticalAssetsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/critical_assets",
                "operation_id": "list_security_monitoring_critical_assets",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_monitoring_datasets_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringDatasetsListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/datasets",
                "operation_id": "list_security_monitoring_datasets",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
                    "location": "query",
                },
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_monitoring_histsignals_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalsListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/siem-historical-detections/histsignals",
                "operation_id": "list_security_monitoring_histsignals",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "filter_from": {
                    "openapi_types": (datetime,),
                    "attribute": "filter[from]",
                    "location": "query",
                },
                "filter_to": {
                    "openapi_types": (datetime,),
                    "attribute": "filter[to]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (SecurityMonitoringSignalsSort,),
                    "attribute": "sort",
                    "location": "query",
                },
                "page_cursor": {
                    "openapi_types": (str,),
                    "attribute": "page[cursor]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 1000,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_monitoring_integration_configs_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringIntegrationConfigsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/integration_config",
                "operation_id": "list_security_monitoring_integration_configs",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_integration_type": {
                    "openapi_types": (SecurityMonitoringIntegrationType,),
                    "attribute": "filter[integration_type]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_monitoring_rules_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringListRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules",
                "operation_id": "list_security_monitoring_rules",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "query": {
                    "openapi_types": (str,),
                    "attribute": "query",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (SecurityMonitoringRuleSort,),
                    "attribute": "sort",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_monitoring_signals_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalsListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals",
                "operation_id": "list_security_monitoring_signals",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "filter_from": {
                    "openapi_types": (datetime,),
                    "attribute": "filter[from]",
                    "location": "query",
                },
                "filter_to": {
                    "openapi_types": (datetime,),
                    "attribute": "filter[to]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (SecurityMonitoringSignalsSort,),
                    "attribute": "sort",
                    "location": "query",
                },
                "page_cursor": {
                    "openapi_types": (str,),
                    "attribute": "page[cursor]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 1000,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_monitoring_suppressions_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringPaginatedSuppressionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/suppressions",
                "operation_id": "list_security_monitoring_suppressions",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "query": {
                    "openapi_types": (str,),
                    "attribute": "query",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (SecurityMonitoringSuppressionSort,),
                    "attribute": "sort",
                    "location": "query",
                },
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._patch_signal_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (NotificationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/signals/notification_rules/{id}",
                "operation_id": "patch_signal_notification_rule",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (PatchNotificationRuleParameters,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._patch_vulnerability_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (NotificationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/vulnerabilities/notification_rules/{id}",
                "operation_id": "patch_vulnerability_notification_rule",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (PatchNotificationRuleParameters,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._publish_security_monitoring_batch_migration_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringBatchMigrationPublishResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/batch-migrations/{batch_id}/publish",
                "operation_id": "publish_security_monitoring_batch_migration",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "batch_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "batch_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringBatchMigrationPublishRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._restore_security_monitoring_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/{rule_id}/restore/{version}",
                "operation_id": "restore_security_monitoring_rule",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "version": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "version",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._run_historical_job_endpoint = _Endpoint(
            settings={
                "response_type": (JobCreateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/siem-historical-detections/jobs",
                "operation_id": "run_historical_job",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (RunHistoricalJobRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._search_remediation_groups_endpoint = _Endpoint(
            settings={
                "response_type": (SearchRemediationGroupsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/remediation_groups",
                "operation_id": "search_remediation_groups",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_finding_type": {
                    "openapi_types": ([RemediationGroupFindingType],),
                    "attribute": "filter[finding_type]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "filter_status": {
                    "openapi_types": ([RemediationGroupStatus],),
                    "attribute": "filter[status]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_assignee_id": {
                    "validation": {
                        "max_items": 50,
                    },
                    "openapi_types": ([str],),
                    "attribute": "filter[assignee_id]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
                    "location": "query",
                },
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 100,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (RemediationGroupInclude,),
                    "attribute": "include",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._search_security_monitoring_histsignals_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalsListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/siem-historical-detections/histsignals/search",
                "operation_id": "search_security_monitoring_histsignals",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "openapi_types": (SecurityMonitoringSignalListRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._search_security_monitoring_signals_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalsListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/search",
                "operation_id": "search_security_monitoring_signals",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "openapi_types": (SecurityMonitoringSignalListRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._send_security_monitoring_notification_preview_endpoint = _Endpoint(
            settings={
                "response_type": (NotificationRulePreviewResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/notification_rules/send_notification_preview",
                "operation_id": "send_security_monitoring_notification_preview",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateNotificationRuleParameters,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._start_security_monitoring_batch_migration_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/batch-migrations/{batch_id}/start",
                "operation_id": "start_security_monitoring_batch_migration",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "batch_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "batch_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._start_security_monitoring_rule_proposal_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleProposalStartResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/proposals",
                "operation_id": "start_security_monitoring_rule_proposal",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleProposalStartRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._test_existing_security_monitoring_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleTestResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/{rule_id}/test",
                "operation_id": "test_existing_security_monitoring_rule",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleTestRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._test_security_monitoring_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleTestResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/test",
                "operation_id": "test_security_monitoring_rule",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleTestRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_filter_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/security_filters/{security_filter_id}",
                "operation_id": "update_security_filter",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "security_filter_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "security_filter_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityFilterUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_monitoring_batch_migration_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringBatchMigrationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/batch-migrations/{batch_id}",
                "operation_id": "update_security_monitoring_batch_migration",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "batch_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "batch_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringBatchMigrationUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_monitoring_batch_migration_resource_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringBatchMigrationResourceResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/batch-migrations/{batch_id}/resources/{resource_id}",
                "operation_id": "update_security_monitoring_batch_migration_resource",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "batch_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "batch_id",
                    "location": "path",
                },
                "resource_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "resource_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringBatchMigrationResourceUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_monitoring_critical_asset_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringCriticalAssetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/critical_assets/{critical_asset_id}",
                "operation_id": "update_security_monitoring_critical_asset",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "critical_asset_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "critical_asset_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringCriticalAssetUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_monitoring_dataset_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/datasets/{dataset_id}",
                "operation_id": "update_security_monitoring_dataset",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "dataset_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "dataset_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringDatasetUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_monitoring_integration_config_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringIntegrationConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/integration_config/{integration_config_id}",
                "operation_id": "update_security_monitoring_integration_config",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "integration_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "integration_config_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringIntegrationConfigUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_monitoring_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/{rule_id}",
                "operation_id": "update_security_monitoring_rule",
                "http_method": "PUT",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleUpdatePayload,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_monitoring_suppression_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSuppressionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/suppressions/{suppression_id}",
                "operation_id": "update_security_monitoring_suppression",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "suppression_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "suppression_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringSuppressionUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._validate_security_monitoring_integration_config_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/integration_config/{integration_config_id}/validate",
                "operation_id": "validate_security_monitoring_integration_config",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "integration_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "integration_config_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._validate_security_monitoring_integration_credentials_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/integration_config/validate",
                "operation_id": "validate_security_monitoring_integration_credentials",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringIntegrationCredentialsValidateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._validate_security_monitoring_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/validation",
                "operation_id": "validate_security_monitoring_rule",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleValidatePayload,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._validate_security_monitoring_suppression_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/configuration/suppressions/validation",
                "operation_id": "validate_security_monitoring_suppression",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringSuppressionCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def activate_content_pack(
        self,
        content_pack_id: str,
    ) -> None:
        """Activate content pack.

        Activate a Cloud SIEM content pack. This operation configures the necessary
        log filters or security filters depending on the pricing model and updates the content
        pack activation state.

        :param content_pack_id: The ID of the content pack to activate (for example, ``aws-cloudtrail`` ).
        :type content_pack_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["content_pack_id"] = content_pack_id

        return self._activate_content_pack_endpoint.call_with_http_info(**kwargs)

    def activate_integration(
        self,
        integration_type: str,
        *,
        body: Union[SecurityMonitoringIntegrationActivateRequest, UnsetType] = unset,
    ) -> SecurityMonitoringIntegrationConfigResponse:
        """Activate an entity context sync integration.

        Activate an entity context sync integration for a source type that does not require manually
        supplied credentials (for example, Entra ID). If an integration of this type already exists,
        it is returned (re-enabling it first if it was disabled) instead of creating a duplicate.

        :param integration_type: The integration type to activate (for example, ``entra_id`` ).
        :type integration_type: str
        :param body: Optional configuration overrides for the integration to activate.
        :type body: SecurityMonitoringIntegrationActivateRequest, optional
        :rtype: SecurityMonitoringIntegrationConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["integration_type"] = integration_type

        if body is not unset:
            kwargs["body"] = body

        return self._activate_integration_endpoint.call_with_http_info(**kwargs)

    def batch_get_security_monitoring_dataset_dependencies(
        self,
        body: SecurityMonitoringDatasetDependenciesRequest,
    ) -> SecurityMonitoringDatasetDependenciesResponse:
        """Get dataset dependencies.

        Return, for each of the requested datasets, the list of detection rules that depend
        on it. Useful for understanding the impact of updating or deleting a dataset.

        :type body: SecurityMonitoringDatasetDependenciesRequest
        :rtype: SecurityMonitoringDatasetDependenciesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._batch_get_security_monitoring_dataset_dependencies_endpoint.call_with_http_info(**kwargs)

    def bulk_convert_existing_security_monitoring_rules(
        self,
        body: SecurityMonitoringRuleConvertBulkPayload,
    ) -> file_type:
        """Bulk convert rules to Terraform.

        Convert a list of existing security monitoring rules to Terraform for the Datadog provider
        resource ``datadog_security_monitoring_rule``. Returns a ZIP archive containing one Terraform
        file per rule. You can convert rules for the following types:

        * App and API Protection
        * Cloud SIEM (log detection and signal correlation)
        * Workload Protection

        :type body: SecurityMonitoringRuleConvertBulkPayload
        :rtype: file_type
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._bulk_convert_existing_security_monitoring_rules_endpoint.call_with_http_info(**kwargs)

    def bulk_create_sample_log_generation_subscriptions(
        self,
        body: SampleLogGenerationBulkSubscriptionRequest,
    ) -> SampleLogGenerationBulkSubscriptionResponse:
        """Bulk subscribe to sample log generation.

        Subscribe to sample log generation for multiple Cloud SIEM content packs in a single call.
        Each requested content pack is processed independently; the response includes a per-item
        status so partial successes can be inspected.

        **Availability** : this endpoint is restricted to Cloud SIEM trial organizations on an
        eligible pricing model. Non-trial orgs receive ``403 Forbidden`` , the feature flag may also reject
        requests with ``400 Bad Request`` , and legacy pricing tiers receive per-item responses with ``status: not_available``.

        :param body: The content packs to subscribe to and the desired duration of the subscriptions.
        :type body: SampleLogGenerationBulkSubscriptionRequest
        :rtype: SampleLogGenerationBulkSubscriptionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._bulk_create_sample_log_generation_subscriptions_endpoint.call_with_http_info(**kwargs)

    def bulk_delete_security_monitoring_rules(
        self,
        body: SecurityMonitoringRuleBulkDeletePayload,
    ) -> SecurityMonitoringRuleBulkDeleteResponse:
        """Bulk delete security monitoring rules.

        Delete multiple security monitoring rules in a single request. Default rules cannot be deleted.

        :type body: SecurityMonitoringRuleBulkDeletePayload
        :rtype: SecurityMonitoringRuleBulkDeleteResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._bulk_delete_security_monitoring_rules_endpoint.call_with_http_info(**kwargs)

    def bulk_edit_security_monitoring_signals(
        self,
        body: SecurityMonitoringSignalsBulkUpdateRequest,
    ) -> SecurityMonitoringSignalsBulkTriageUpdateResponse:
        """Bulk update security signals.

        Update the triage state or assignee of multiple security signals at once.
        The maximum number of signals that can be updated in a single request is 199.

        :param body: Attributes describing the signal updates.
        :type body: SecurityMonitoringSignalsBulkUpdateRequest
        :rtype: SecurityMonitoringSignalsBulkTriageUpdateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._bulk_edit_security_monitoring_signals_endpoint.call_with_http_info(**kwargs)

    def bulk_edit_security_monitoring_signals_assignee(
        self,
        body: SecurityMonitoringSignalsBulkAssigneeUpdateRequest,
    ) -> SecurityMonitoringSignalsBulkTriageUpdateResponse:
        """Bulk update triage assignee of security signals.

        Change the triage assignees of multiple security signals at once.
        The maximum number of signals that can be updated in a single request is 199.

        :param body: Attributes describing the signal assignee updates.
        :type body: SecurityMonitoringSignalsBulkAssigneeUpdateRequest
        :rtype: SecurityMonitoringSignalsBulkTriageUpdateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._bulk_edit_security_monitoring_signals_assignee_endpoint.call_with_http_info(**kwargs)

    def bulk_edit_security_monitoring_signals_state(
        self,
        body: SecurityMonitoringSignalsBulkStateUpdateRequest,
    ) -> SecurityMonitoringSignalsBulkTriageUpdateResponse:
        """Bulk update triage state of security signals.

        Change the triage states of multiple security signals at once.
        The maximum number of signals that can be updated in a single request is 199.

        :param body: Attributes describing the signal state updates.
        :type body: SecurityMonitoringSignalsBulkStateUpdateRequest
        :rtype: SecurityMonitoringSignalsBulkTriageUpdateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._bulk_edit_security_monitoring_signals_state_endpoint.call_with_http_info(**kwargs)

    def bulk_export_security_monitoring_rules(
        self,
        body: SecurityMonitoringRuleBulkExportPayload,
    ) -> file_type:
        """Bulk export security monitoring rules.

        Export a list of security monitoring rules as a ZIP file containing JSON rule definitions.
        The endpoint accepts a list of rule IDs and returns a ZIP archive where each rule is
        saved as a separate JSON file named after the rule.

        :type body: SecurityMonitoringRuleBulkExportPayload
        :rtype: file_type
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._bulk_export_security_monitoring_rules_endpoint.call_with_http_info(**kwargs)

    def bulk_export_security_monitoring_terraform_resources(
        self,
        resource_type: SecurityMonitoringTerraformResourceType,
        body: SecurityMonitoringTerraformBulkExportRequest,
    ) -> file_type:
        """Export security monitoring resources to Terraform.

        Export multiple security monitoring resources to Terraform, packaged as a zip archive.
        The ``resource_type`` path parameter specifies the type of resources to export
        and must be one of ``suppressions`` , ``critical_assets`` , ``security_filters`` , or ``rules``.
        A maximum of 1000 resources can be exported in a single request.
        For ``rules`` , partner rules cannot be exported and return a 400 error.

        :param resource_type: The type of security monitoring resource to export.
        :type resource_type: SecurityMonitoringTerraformResourceType
        :param body: The resource IDs to export.
        :type body: SecurityMonitoringTerraformBulkExportRequest
        :rtype: file_type
        """
        kwargs: Dict[str, Any] = {}
        kwargs["resource_type"] = resource_type

        kwargs["body"] = body

        return self._bulk_export_security_monitoring_terraform_resources_endpoint.call_with_http_info(**kwargs)

    def cancel_historical_job(
        self,
        job_id: str,
    ) -> None:
        """Cancel a historical job.

        Cancel a historical job.

        :param job_id: The ID of the job.
        :type job_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["job_id"] = job_id

        return self._cancel_historical_job_endpoint.call_with_http_info(**kwargs)

    def cancel_security_monitoring_batch_migration(
        self,
        batch_id: UUID,
    ) -> None:
        """Cancel a batch migration.

        Cancel an ``in_progress`` batch migration. Resources that are ``pending`` or ``in_progress``
        become ``canceled``. Resources that are already ``completed`` or ``failed`` keep their status
        and output, so completed resources can still be published. Canceling a ``canceled`` batch
        migration succeeds, so the request can be safely retried. Returns ``409 Conflict`` if the
        batch migration is ``draft`` or ``completed``.

        :param batch_id: The UUID of the batch migration.
        :type batch_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["batch_id"] = batch_id

        return self._cancel_security_monitoring_batch_migration_endpoint.call_with_http_info(**kwargs)

    def convert_existing_security_monitoring_rule(
        self,
        rule_id: str,
    ) -> SecurityMonitoringRuleConvertResponse:
        """Convert an existing rule from JSON to Terraform.

        Convert an existing rule from JSON to Terraform for Datadog provider
        resource ``datadog_security_monitoring_rule``. You can do so for the following rule types:

        * App and API Protection
        * Cloud SIEM (log detection and signal correlation)
        * Workload Protection

        You can convert Cloud Security configuration rules using Terraform's `Datadog Cloud Configuration Rule resource <https://registry.terraform.io/providers/DataDog/datadog/latest/docs/resources/cloud_configuration_rule>`_.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :rtype: SecurityMonitoringRuleConvertResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._convert_existing_security_monitoring_rule_endpoint.call_with_http_info(**kwargs)

    def convert_job_result_to_signal(
        self,
        body: ConvertJobResultsToSignalsRequest,
    ) -> None:
        """Convert a job result to a signal.

        Convert a job result to a signal.

        :type body: ConvertJobResultsToSignalsRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._convert_job_result_to_signal_endpoint.call_with_http_info(**kwargs)

    def convert_security_monitoring_rule_from_json_to_terraform(
        self,
        body: Union[
            SecurityMonitoringRuleConvertPayload,
            SecurityMonitoringStandardRulePayload,
            SecurityMonitoringSignalRulePayload,
        ],
    ) -> SecurityMonitoringRuleConvertResponse:
        """Convert a rule from JSON to Terraform.

        Convert a rule that doesn't (yet) exist from JSON to Terraform for Datadog provider
        resource ``datadog_security_monitoring_rule``. You can do so for the following rule types:

        * App and API Protection
        * Cloud SIEM (log detection and signal correlation)
        * Workload Protection

        You can convert Cloud Security configuration rules using Terraform's `Datadog Cloud Configuration Rule resource <https://registry.terraform.io/providers/DataDog/datadog/latest/docs/resources/cloud_configuration_rule>`_.

        :type body: SecurityMonitoringRuleConvertPayload
        :rtype: SecurityMonitoringRuleConvertResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._convert_security_monitoring_rule_from_json_to_terraform_endpoint.call_with_http_info(**kwargs)

    def convert_security_monitoring_terraform_resource(
        self,
        resource_type: SecurityMonitoringTerraformResourceType,
        body: SecurityMonitoringTerraformConvertRequest,
    ) -> SecurityMonitoringTerraformExportResponse:
        """Convert security monitoring resource to Terraform.

        Convert a security monitoring resource that doesn't (yet) exist from JSON to Terraform.
        The ``resource_type`` path parameter specifies the type of resource to convert
        and must be one of ``suppressions`` , ``critical_assets`` , ``security_filters`` , or ``rules``.

        :param resource_type: The type of security monitoring resource to export.
        :type resource_type: SecurityMonitoringTerraformResourceType
        :param body: The resource JSON to convert.
        :type body: SecurityMonitoringTerraformConvertRequest
        :rtype: SecurityMonitoringTerraformExportResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["resource_type"] = resource_type

        kwargs["body"] = body

        return self._convert_security_monitoring_terraform_resource_endpoint.call_with_http_info(**kwargs)

    def create_io_c_triage_state(
        self,
        body: IoCTriageWriteRequest,
    ) -> IoCTriageWriteResponse:
        """Create or update an indicator triage state.

        Set the triage state of an indicator of compromise (IoC). This creates or
        updates the triage state for the indicator in your organization.

        :param body: The triage state to set for the indicator.
        :type body: IoCTriageWriteRequest
        :rtype: IoCTriageWriteResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_io_c_triage_state_endpoint.call_with_http_info(**kwargs)

    def create_sample_log_generation_subscription(
        self,
        body: SampleLogGenerationSubscriptionCreateRequest,
    ) -> SampleLogGenerationSubscriptionResponse:
        """Subscribe to sample log generation.

        Subscribe to sample log generation for a Cloud SIEM content pack. Sample logs for the
        requested content pack are injected into the Logs platform for the duration of the subscription,
        so detection rules can be exercised without onboarding the underlying integration first.

        **Availability** : this endpoint is restricted to Cloud SIEM trial organizations on an
        eligible pricing model. Non-trial orgs receive ``403 Forbidden`` , the feature flag may also reject
        requests with ``400 Bad Request`` , and legacy pricing tiers receive a response with ``status: not_available``.

        :param body: The content pack to subscribe to and the desired duration of the subscription.
        :type body: SampleLogGenerationSubscriptionCreateRequest
        :rtype: SampleLogGenerationSubscriptionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_sample_log_generation_subscription_endpoint.call_with_http_info(**kwargs)

    def create_security_filter(
        self,
        body: SecurityFilterCreateRequest,
    ) -> SecurityFilterResponse:
        """Create a security filter.

        Create a security filter.

        See the `security filter guide <https://docs.datadoghq.com/security_platform/guide/how-to-setup-security-filters-using-security-monitoring-api/>`_
        for more examples.

        :param body: The definition of the new security filter.
        :type body: SecurityFilterCreateRequest
        :rtype: SecurityFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_filter_endpoint.call_with_http_info(**kwargs)

    def create_security_monitoring_batch_migration(
        self,
        body: SecurityMonitoringBatchMigrationCreateRequest,
    ) -> SecurityMonitoringBatchMigrationResponse:
        """Create a batch migration.

        Create a batch migration in the ``draft`` status, together with 1 to 100 initial
        resources. Each resource holds one source rule to translate into a Cloud SIEM detection
        rule. To load more rules, add them with the add resources endpoint before starting the
        batch migration. A batch migration can hold up to 1000 resources. The response does not
        include the created resources: list the resources of the batch migration to retrieve them.
        Alternatively, use the start-a-rule-proposal endpoint to get a single proposed rule.

        :type body: SecurityMonitoringBatchMigrationCreateRequest
        :rtype: SecurityMonitoringBatchMigrationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_monitoring_batch_migration_endpoint.call_with_http_info(**kwargs)

    def create_security_monitoring_batch_migration_resources(
        self,
        batch_id: UUID,
        body: SecurityMonitoringBatchMigrationResourcesCreateRequest,
    ) -> SecurityMonitoringBatchMigrationResourcesCreateResponse:
        """Add resources to a batch migration.

        Add 1 to 1000 resources to a ``draft`` batch migration. Returns ``409 Conflict`` if the
        batch migration is not ``draft`` , and ``400 Bad Request`` if the batch migration would
        contain more than 1000 resources.

        :param batch_id: The UUID of the batch migration.
        :type batch_id: UUID
        :type body: SecurityMonitoringBatchMigrationResourcesCreateRequest
        :rtype: SecurityMonitoringBatchMigrationResourcesCreateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["batch_id"] = batch_id

        kwargs["body"] = body

        return self._create_security_monitoring_batch_migration_resources_endpoint.call_with_http_info(**kwargs)

    def create_security_monitoring_critical_asset(
        self,
        body: SecurityMonitoringCriticalAssetCreateRequest,
    ) -> SecurityMonitoringCriticalAssetResponse:
        """Create a critical asset.

        Create a new dynamic severity rule (previously called critical assets).

        :param body: The definition of the new critical asset.
        :type body: SecurityMonitoringCriticalAssetCreateRequest
        :rtype: SecurityMonitoringCriticalAssetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_monitoring_critical_asset_endpoint.call_with_http_info(**kwargs)

    def create_security_monitoring_dataset(
        self,
        body: SecurityMonitoringDatasetCreateRequest,
    ) -> SecurityMonitoringDatasetCreateResponse:
        """Create a dataset.

        Create a new Cloud SIEM dataset. A dataset bundles a data source, a set of
        indexes, and a search query that can be referenced from detection rules.

        :type body: SecurityMonitoringDatasetCreateRequest
        :rtype: SecurityMonitoringDatasetCreateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_monitoring_dataset_endpoint.call_with_http_info(**kwargs)

    def create_security_monitoring_integration_config(
        self,
        body: SecurityMonitoringIntegrationConfigCreateRequest,
    ) -> SecurityMonitoringIntegrationConfigResponse:
        """Create an entity context sync configuration.

        Create a new entity context sync configuration so Cloud SIEM can ingest entities from an external
        source. The credentials provided in ``secrets`` are validated against the source before the configuration
        is stored and never returned in subsequent responses.

        :param body: The definition of the new integration configuration.
        :type body: SecurityMonitoringIntegrationConfigCreateRequest
        :rtype: SecurityMonitoringIntegrationConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_monitoring_integration_config_endpoint.call_with_http_info(**kwargs)

    def create_security_monitoring_rule(
        self,
        body: Union[
            SecurityMonitoringRuleCreatePayload,
            SecurityMonitoringStandardRuleCreatePayload,
            SecurityMonitoringSignalRuleCreatePayload,
            CloudConfigurationRuleCreatePayload,
        ],
    ) -> SecurityMonitoringRuleResponse:
        """Create a detection rule.

        Create a detection rule.

        :type body: SecurityMonitoringRuleCreatePayload
        :rtype: SecurityMonitoringRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_monitoring_rule_endpoint.call_with_http_info(**kwargs)

    def create_security_monitoring_suppression(
        self,
        body: SecurityMonitoringSuppressionCreateRequest,
    ) -> SecurityMonitoringSuppressionResponse:
        """Create a suppression rule.

        Create a new suppression rule.

        :param body: The definition of the new suppression rule.
        :type body: SecurityMonitoringSuppressionCreateRequest
        :rtype: SecurityMonitoringSuppressionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_monitoring_suppression_endpoint.call_with_http_info(**kwargs)

    def create_signal_notification_rule(
        self,
        body: CreateNotificationRuleParameters,
    ) -> NotificationRuleResponse:
        """Create a new signal-based notification rule.

        Create a new notification rule for security signals and return the created rule.
        Set ``selectors.trigger_source`` to ``security_signals``. The signal routes only return rules with that trigger
        source, so a rule with ``security_findings`` is read through ``GetVulnerabilityNotificationRules`` instead.
        To notify on security findings, use ``CreateVulnerabilityNotificationRule``.
        ``selectors.rule_types`` accepts the signal rule types ``application_security`` , ``log_detection`` ,
        ``workload_security`` , and ``signal_correlation``.
        Give at least one; finding rule types are rejected.
        ``selectors.severities`` accepts ``critical`` , ``high`` , ``medium`` , ``low`` , and ``info`` ; ``unknown`` is rejected.
        ``selectors.query`` is at most 6,000 characters.
        Each entry in ``targets`` is a handle that starts with ``@`` , such as an email address
        ( ``@john.doe@email.com`` ) or an integration handle ( ``@slack-<VALUES>`` ); see ``targets``.
        ``time_aggregation`` is only available for finding-based rules: omit it or set it to ``0``.
        Trial organizations can't use email address targets: the request returns 400.
        Rule names must be unique in the organization (case-insensitive); a duplicate name returns 409.
        An organization can have at most 1,000 signal-based rules; past that, the request returns 429.

        :param body: The body of the create notification rule request is composed of the rule type and the rule attributes:
            the rule name, the selectors, the notification targets, and the rule enabled status.
        :type body: CreateNotificationRuleParameters
        :rtype: NotificationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_signal_notification_rule_endpoint.call_with_http_info(**kwargs)

    def create_vulnerability_notification_rule(
        self,
        body: CreateNotificationRuleParameters,
    ) -> NotificationRuleResponse:
        """Create a new vulnerability-based notification rule.

        Create a new notification rule for security findings and return the created rule.
        Set ``selectors.trigger_source`` to ``security_findings``. The finding routes only return rules with that
        trigger source, so a rule with ``security_signals`` is read through ``GetSignalNotificationRules`` instead.
        To notify on security signals, use ``CreateSignalNotificationRule``.
        ``selectors.rule_types`` accepts the finding rule types ``application_code_vulnerability`` ,
        ``application_library_vulnerability`` , ``attack_path`` , ``container_image_vulnerability`` , ``identity_risk`` ,
        ``misconfiguration`` , ``api_security`` , ``host_vulnerability`` , ``iac_misconfiguration`` , ``sast_vulnerability`` ,
        ``secret_vulnerability`` , ``workload_activity`` , ``sensitive_data`` , and ``serverless_function_code_vulnerability``.
        Give at least one; signal rule types are rejected.
        ``selectors.severities`` accepts ``critical`` , ``high`` , ``medium`` , ``low`` , and ``info`` ; ``unknown`` is rejected.
        ``selectors.query`` is at most 6,000 characters, and can't filter on attributes in the ``@workflow`` or ``@_dd``
        namespaces, on ``@status`` , or on ``@compliance.evaluation``.
        Each entry in ``targets`` is a handle that starts with ``@`` , such as an email address
        ( ``@john.doe@email.com`` ) or an integration handle ( ``@slack-<VALUES>`` ); see ``targets``.
        ``time_aggregation`` is a rolling window in seconds, from ``1800`` (30 minutes) to ``2592000`` (30 days); omit it
        or set it to ``0`` for no aggregation.
        Trial organizations can't use email address targets: the request returns 400.
        Rule names must be unique in the organization (case-insensitive); a duplicate name returns 409.
        An organization can have at most 1,000 finding-based rules; past that, the request returns 429.

        :param body: The body of the create notification rule request is composed of the rule type and the rule attributes:
            the rule name, the selectors, the notification targets, and the rule enabled status.
        :type body: CreateNotificationRuleParameters
        :rtype: NotificationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_vulnerability_notification_rule_endpoint.call_with_http_info(**kwargs)

    def deactivate_content_pack(
        self,
        content_pack_id: str,
    ) -> None:
        """Deactivate content pack.

        Deactivate a Cloud SIEM content pack. This operation removes the content pack's
        configuration from log filters or security filters and updates the content pack activation state.

        :param content_pack_id: The ID of the content pack to deactivate (for example, ``aws-cloudtrail`` ).
        :type content_pack_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["content_pack_id"] = content_pack_id

        return self._deactivate_content_pack_endpoint.call_with_http_info(**kwargs)

    def deactivate_integration(
        self,
        integration_type: str,
    ) -> SecurityMonitoringIntegrationConfigResponse:
        """Deactivate an entity context sync integration.

        Deactivate all active entity context sync integrations of the given source type (for example, Entra ID).

        :param integration_type: The integration type to deactivate (for example, ``entra_id`` ).
        :type integration_type: str
        :rtype: SecurityMonitoringIntegrationConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["integration_type"] = integration_type

        return self._deactivate_integration_endpoint.call_with_http_info(**kwargs)

    def delete_historical_job(
        self,
        job_id: str,
    ) -> None:
        """Delete an existing job.

        Delete an existing job.

        :param job_id: The ID of the job.
        :type job_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["job_id"] = job_id

        return self._delete_historical_job_endpoint.call_with_http_info(**kwargs)

    def delete_sample_log_generation_subscription(
        self,
        content_pack_id: str,
    ) -> SampleLogGenerationSubscriptionResponse:
        """Unsubscribe from sample log generation.

        Unsubscribe from sample log generation for a Cloud SIEM content pack.
        After unsubscribing, no more sample logs are generated for the requested content pack.

        **Availability** : this endpoint is restricted to Cloud SIEM trial organizations on an
        eligible pricing model. Non-trial orgs receive ``403 Forbidden`` , the feature flag may also reject
        requests with ``400 Bad Request`` , and legacy pricing tiers receive a response with ``status: not_available``.

        :param content_pack_id: The identifier of the Cloud SIEM content pack to operate on (for example, ``aws-cloudtrail`` ).
        :type content_pack_id: str
        :rtype: SampleLogGenerationSubscriptionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["content_pack_id"] = content_pack_id

        return self._delete_sample_log_generation_subscription_endpoint.call_with_http_info(**kwargs)

    def delete_security_filter(
        self,
        security_filter_id: str,
    ) -> None:
        """Delete a security filter.

        Delete a specific security filter.

        :param security_filter_id: The ID of the security filter.
        :type security_filter_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["security_filter_id"] = security_filter_id

        return self._delete_security_filter_endpoint.call_with_http_info(**kwargs)

    def delete_security_monitoring_batch_migration(
        self,
        batch_id: UUID,
    ) -> None:
        """Delete a batch migration.

        Delete a batch migration and its resources. Detection rules that were already
        published are not deleted. Returns ``409 Conflict`` while any resource is ``in_progress``
        or ``publishing`` : cancel the batch migration, or wait for publishing to finish, and
        then try again.

        :param batch_id: The UUID of the batch migration.
        :type batch_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["batch_id"] = batch_id

        return self._delete_security_monitoring_batch_migration_endpoint.call_with_http_info(**kwargs)

    def delete_security_monitoring_batch_migration_resources(
        self,
        batch_id: UUID,
        body: SecurityMonitoringBatchMigrationResourcesDeleteRequest,
    ) -> None:
        """Delete resources from a batch migration.

        Delete resources from a batch migration. The request is all-or-nothing: it returns
        ``404 Not Found`` if any resource does not exist, and ``409 Conflict`` if any resource is
        ``in_progress`` or ``publishing``. In both cases nothing is deleted. Duplicate resource IDs
        are ignored. Detection rules already published from the deleted resources are not deleted.

        :param batch_id: The UUID of the batch migration.
        :type batch_id: UUID
        :type body: SecurityMonitoringBatchMigrationResourcesDeleteRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["batch_id"] = batch_id

        kwargs["body"] = body

        return self._delete_security_monitoring_batch_migration_resources_endpoint.call_with_http_info(**kwargs)

    def delete_security_monitoring_critical_asset(
        self,
        critical_asset_id: str,
    ) -> None:
        """Delete a critical asset.

        Delete a specific dynamic severity rule (previously called critical assets).

        :param critical_asset_id: The ID of the critical asset.
        :type critical_asset_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["critical_asset_id"] = critical_asset_id

        return self._delete_security_monitoring_critical_asset_endpoint.call_with_http_info(**kwargs)

    def delete_security_monitoring_dataset(
        self,
        dataset_id: str,
    ) -> None:
        """Delete a dataset.

        Delete a Cloud SIEM dataset. Out-of-the-box datasets cannot be deleted and
        deleting a dataset that is referenced by a detection rule is rejected.

        :param dataset_id: The UUID of the dataset.
        :type dataset_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["dataset_id"] = dataset_id

        return self._delete_security_monitoring_dataset_endpoint.call_with_http_info(**kwargs)

    def delete_security_monitoring_integration_config(
        self,
        integration_config_id: str,
    ) -> None:
        """Delete an entity context sync configuration.

        Delete an entity context sync configuration. Cloud SIEM stops ingesting entities from this source,
        and the credentials stored for the configuration are removed from the secrets store.

        :param integration_config_id: The ID of the entity context sync configuration.
        :type integration_config_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["integration_config_id"] = integration_config_id

        return self._delete_security_monitoring_integration_config_endpoint.call_with_http_info(**kwargs)

    def delete_security_monitoring_rule(
        self,
        rule_id: str,
    ) -> None:
        """Delete an existing rule.

        Delete an existing rule. Default rules cannot be deleted.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_monitoring_rule_endpoint.call_with_http_info(**kwargs)

    def delete_security_monitoring_suppression(
        self,
        suppression_id: str,
    ) -> None:
        """Delete a suppression rule.

        Delete a specific suppression rule.

        :param suppression_id: The ID of the suppression rule
        :type suppression_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["suppression_id"] = suppression_id

        return self._delete_security_monitoring_suppression_endpoint.call_with_http_info(**kwargs)

    def delete_signal_notification_rule(
        self,
        id: str,
    ) -> None:
        """Delete a signal-based notification rule.

        Delete a notification rule for security signals.
        Get the rule ``id`` from ``GetSignalNotificationRules``.
        This route doesn't check the rule's ``trigger_source`` , so make sure the ``id`` belongs to a signal rule.
        To stop notifications without deleting the rule, set ``enabled`` to ``false`` with
        ``PatchSignalNotificationRule`` instead.

        :param id: ID of the notification rule, as returned in ``data[].id`` by ``GetSignalNotificationRules``.
        :type id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._delete_signal_notification_rule_endpoint.call_with_http_info(**kwargs)

    def delete_vulnerability_notification_rule(
        self,
        id: str,
    ) -> None:
        """Delete a vulnerability-based notification rule.

        Delete a notification rule for security findings.
        Get the rule ``id`` from ``GetVulnerabilityNotificationRules``.
        This route doesn't check the rule's ``trigger_source`` , so make sure the ``id`` belongs to a finding rule.
        To stop notifications without deleting the rule, set ``enabled`` to ``false`` with
        ``PatchVulnerabilityNotificationRule`` instead.

        :param id: ID of the notification rule, as returned in ``data[].id`` by ``GetVulnerabilityNotificationRules``.
        :type id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._delete_vulnerability_notification_rule_endpoint.call_with_http_info(**kwargs)

    def edit_security_monitoring_signal(
        self,
        signal_id: str,
        body: SecurityMonitoringSignalUpdateRequest,
    ) -> SecurityMonitoringSignalTriageUpdateResponse:
        """Update security signal triage state or assignee.

        Update the triage state or assignee of a security signal.

        :param signal_id: The ID of the signal.
        :type signal_id: str
        :param body: Attributes describing the signal triage state or assignee update.
        :type body: SecurityMonitoringSignalUpdateRequest
        :rtype: SecurityMonitoringSignalTriageUpdateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["signal_id"] = signal_id

        kwargs["body"] = body

        return self._edit_security_monitoring_signal_endpoint.call_with_http_info(**kwargs)

    def edit_security_monitoring_signal_assignee(
        self,
        signal_id: str,
        body: SecurityMonitoringSignalAssigneeUpdateRequest,
    ) -> SecurityMonitoringSignalTriageUpdateResponse:
        """Modify the triage assignee of a security signal.

        Modify the triage assignee of a security signal.

        :param signal_id: The ID of the signal.
        :type signal_id: str
        :param body: Attributes describing the signal update.
        :type body: SecurityMonitoringSignalAssigneeUpdateRequest
        :rtype: SecurityMonitoringSignalTriageUpdateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["signal_id"] = signal_id

        kwargs["body"] = body

        return self._edit_security_monitoring_signal_assignee_endpoint.call_with_http_info(**kwargs)

    def edit_security_monitoring_signal_incidents(
        self,
        signal_id: str,
        body: SecurityMonitoringSignalIncidentsUpdateRequest,
    ) -> SecurityMonitoringSignalTriageUpdateResponse:
        """Change the related incidents of a security signal.

        Change the related incidents for a security signal.

        :param signal_id: The ID of the signal.
        :type signal_id: str
        :param body: Attributes describing the signal update.
        :type body: SecurityMonitoringSignalIncidentsUpdateRequest
        :rtype: SecurityMonitoringSignalTriageUpdateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["signal_id"] = signal_id

        kwargs["body"] = body

        return self._edit_security_monitoring_signal_incidents_endpoint.call_with_http_info(**kwargs)

    def edit_security_monitoring_signal_state(
        self,
        signal_id: str,
        body: SecurityMonitoringSignalStateUpdateRequest,
    ) -> SecurityMonitoringSignalTriageUpdateResponse:
        """Change the triage state of a security signal.

        Change the triage state of a security signal.

        :param signal_id: The ID of the signal.
        :type signal_id: str
        :param body: Attributes describing the signal update.
        :type body: SecurityMonitoringSignalStateUpdateRequest
        :rtype: SecurityMonitoringSignalTriageUpdateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["signal_id"] = signal_id

        kwargs["body"] = body

        return self._edit_security_monitoring_signal_state_endpoint.call_with_http_info(**kwargs)

    def export_security_monitoring_terraform_resource(
        self,
        resource_type: SecurityMonitoringTerraformResourceType,
        resource_id: str,
    ) -> SecurityMonitoringTerraformExportResponse:
        """Export security monitoring resource to Terraform.

        Export a security monitoring resource to a Terraform configuration.
        The ``resource_type`` path parameter specifies the type of resource to export
        and must be one of ``suppressions`` , ``critical_assets`` , ``security_filters`` , or ``rules``.
        For ``rules`` , partner rules cannot be exported and return a 400 error.

        :param resource_type: The type of security monitoring resource to export.
        :type resource_type: SecurityMonitoringTerraformResourceType
        :param resource_id: The ID of the security monitoring resource to export.
        :type resource_id: str
        :rtype: SecurityMonitoringTerraformExportResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["resource_type"] = resource_type

        kwargs["resource_id"] = resource_id

        return self._export_security_monitoring_terraform_resource_endpoint.call_with_http_info(**kwargs)

    def get_aws_identity_center_aws_accounts(
        self,
    ) -> SecurityMonitoringAWSIdentityCenterAWSAccountsResponse:
        """Get AWS IAM Identity Center account prerequisites.

        Get the integrated AWS accounts that the AWS IAM Identity Center entity context sync reads users from, and
        whether users have been collected from them. Collected users are a prerequisite for creating or enabling the
        AWS IAM Identity Center entity context sync configuration. The accounts include AWS Organization management
        accounts and any accounts that users were collected from.

        :rtype: SecurityMonitoringAWSIdentityCenterAWSAccountsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_aws_identity_center_aws_accounts_endpoint.call_with_http_info(**kwargs)

    def get_content_packs_states(
        self,
    ) -> SecurityMonitoringContentPackStatesResponse:
        """Get content pack states.

        Get the activation state, integration status, and log collection status
        for all Cloud SIEM content packs.

        :rtype: SecurityMonitoringContentPackStatesResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_content_packs_states_endpoint.call_with_http_info(**kwargs)

    def get_critical_assets_affecting_rule(
        self,
        rule_id: str,
    ) -> SecurityMonitoringCriticalAssetsResponse:
        """Get critical assets affecting a specific rule.

        Get the list of dynamic severity rules (previously called critical assets) that affect a specific existing rule by the rule's ID.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :rtype: SecurityMonitoringCriticalAssetsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_critical_assets_affecting_rule_endpoint.call_with_http_info(**kwargs)

    def get_entity_context(
        self,
        *,
        query: Union[str, UnsetType] = unset,
        entity_type: Union[EntityContextEntityType, UnsetType] = unset,
        _from: Union[str, UnsetType] = unset,
        to: Union[str, UnsetType] = unset,
        as_of: Union[str, UnsetType] = unset,
        limit: Union[int, UnsetType] = unset,
        page_token: Union[str, UnsetType] = unset,
    ) -> EntityContextResponse:
        """Get entity context.

        Search the Cloud SIEM entity context store for entities that match a query, and return the historical
        revisions of each entity in the requested time range. The endpoint can either return revisions across an
        interval ( ``from`` / ``to`` ) or the snapshot of each entity at a single point in time ( ``as_of`` ); the two modes
        are mutually exclusive.

        :param query: A free-text query (for example, an email address or principal ID) used to filter the entities returned.
        :type query: str, optional
        :param entity_type: The type of entity to retrieve. Only ``siem_entity_identity`` is currently supported.
            Defaults to ``siem_entity_identity``.
        :type entity_type: EntityContextEntityType, optional
        :param _from: The start of the time range to query, as an RFC3339 timestamp or a relative time (for example, ``now-7d`` ).
            Defaults to ``now-7d``. Ignored when ``as_of`` is set.
        :type _from: str, optional
        :param to: The end of the time range to query, as an RFC3339 timestamp or a relative time (for example, ``now`` ).
            Defaults to ``now``. Ignored when ``as_of`` is set.
        :type to: str, optional
        :param as_of: A point in time at which to query the entity revisions, as an RFC3339 timestamp, a Unix timestamp
            (in seconds), or a relative time (for example, ``now-1d`` ). When set, ``from`` and ``to`` are ignored.
            Cannot be combined with custom ``from`` / ``to`` values.
        :type as_of: str, optional
        :param limit: The maximum number of entities to return.
        :type limit: int, optional
        :param page_token: An opaque token used to fetch the next page of results, as returned in ``meta.page.next_token`` of a previous response.
        :type page_token: str, optional
        :rtype: EntityContextResponse
        """
        kwargs: Dict[str, Any] = {}
        if query is not unset:
            kwargs["query"] = query

        if entity_type is not unset:
            kwargs["entity_type"] = entity_type

        if _from is not unset:
            kwargs["_from"] = _from

        if to is not unset:
            kwargs["to"] = to

        if as_of is not unset:
            kwargs["as_of"] = as_of

        if limit is not unset:
            kwargs["limit"] = limit

        if page_token is not unset:
            kwargs["page_token"] = page_token

        return self._get_entity_context_endpoint.call_with_http_info(**kwargs)

    def get_entity_context_recently_updated(
        self,
        *,
        query: Union[str, UnsetType] = unset,
        entity_type: Union[EntityContextEntityType, UnsetType] = unset,
        _from: Union[str, UnsetType] = unset,
        to: Union[str, UnsetType] = unset,
        limit: Union[int, UnsetType] = unset,
        revisions: Union[EntityContextRevisionsMode, UnsetType] = unset,
    ) -> RecentlyUpdatedEntitiesResponse:
        """Get recently updated entity context.

        Get the entities with the most recent updates in the Cloud SIEM entity context store. Entities are ranked
        by the time of their most recent revision in the requested time range, and the top ``limit`` entities are
        returned in that order. This endpoint is not paginated.

        :param query: A free-text query (for example, an email address or principal ID) used to filter the entities returned.
        :type query: str, optional
        :param entity_type: The type of entity to retrieve. Only ``siem_entity_identity`` is currently supported.
            Defaults to ``siem_entity_identity``.
        :type entity_type: EntityContextEntityType, optional
        :param _from: The start of the time range to query, as an RFC3339 timestamp or a relative time (for example, ``now-7d`` ).
            Defaults to ``now-7d``.
        :type _from: str, optional
        :param to: The end of the time range to query, as an RFC3339 timestamp or a relative time (for example, ``now`` ).
            Defaults to ``now``. Entities are ranked by their most recent revision within ``[from, to]``.
        :type to: str, optional
        :param limit: The number of entities to return. Must be between 1 and 100.
        :type limit: int, optional
        :param revisions: Which revisions to return for each entity: ``latest`` returns only the latest revision of each entity as of ``to`` ,
            and ``all`` returns every revision in the requested time range.
        :type revisions: EntityContextRevisionsMode, optional
        :rtype: RecentlyUpdatedEntitiesResponse
        """
        kwargs: Dict[str, Any] = {}
        if query is not unset:
            kwargs["query"] = query

        if entity_type is not unset:
            kwargs["entity_type"] = entity_type

        if _from is not unset:
            kwargs["_from"] = _from

        if to is not unset:
            kwargs["to"] = to

        if limit is not unset:
            kwargs["limit"] = limit

        if revisions is not unset:
            kwargs["revisions"] = revisions

        return self._get_entity_context_recently_updated_endpoint.call_with_http_info(**kwargs)

    def get_entra_id_azure_app_registrations(
        self,
    ) -> SecurityMonitoringEntraIdAzureAppRegistrationsResponse:
        """Get Entra ID Azure App Registration prerequisites.

        Get the Azure App Registrations discovered for the organization and whether at least one of them has
        resource collection enabled, which is a prerequisite for activating the Entra ID entity context sync integration.

        :rtype: SecurityMonitoringEntraIdAzureAppRegistrationsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_entra_id_azure_app_registrations_endpoint.call_with_http_info(**kwargs)

    def get_historical_job(
        self,
        job_id: str,
    ) -> HistoricalJobResponse:
        """Get a job's details.

        Get a job's details.

        :param job_id: The ID of the job.
        :type job_id: str
        :rtype: HistoricalJobResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["job_id"] = job_id

        return self._get_historical_job_endpoint.call_with_http_info(**kwargs)

    def get_indicator_of_compromise(
        self,
        indicator: str,
        *,
        ocsf: Union[bool, UnsetType] = unset,
        include_triage_history: Union[bool, UnsetType] = unset,
        triage_history_limit: Union[int, UnsetType] = unset,
        triage_history_offset: Union[int, UnsetType] = unset,
    ) -> GetIoCIndicatorResponse:
        """Get an indicator of compromise.

        Get detailed information about a specific indicator of compromise (IoC).

        :param indicator: The indicator value to look up (for example, an IP address or domain).
        :type indicator: str
        :param ocsf: When true, return only OCSF field-based matches. When false, return regex/message-based matches.
        :type ocsf: bool, optional
        :param include_triage_history: Include full triage history for the indicator.
        :type include_triage_history: bool, optional
        :param triage_history_limit: Maximum number of triage history events returned. Only applied when ``include_triage_history`` is true.
        :type triage_history_limit: int, optional
        :param triage_history_offset: Pagination offset into the triage history. Only applied when ``include_triage_history`` is true.
        :type triage_history_offset: int, optional
        :rtype: GetIoCIndicatorResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["indicator"] = indicator

        if ocsf is not unset:
            kwargs["ocsf"] = ocsf

        if include_triage_history is not unset:
            kwargs["include_triage_history"] = include_triage_history

        if triage_history_limit is not unset:
            kwargs["triage_history_limit"] = triage_history_limit

        if triage_history_offset is not unset:
            kwargs["triage_history_offset"] = triage_history_offset

        return self._get_indicator_of_compromise_endpoint.call_with_http_info(**kwargs)

    def get_investigation_log_queries_matching_signal(
        self,
        signal_id: str,
    ) -> SecurityMonitoringSignalSuggestedActionsResponse:
        """Get investigation queries for a signal.

        Get the list of investigation log queries available for a given security signal.

        :param signal_id: The ID of the signal.
        :type signal_id: str
        :rtype: SecurityMonitoringSignalSuggestedActionsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["signal_id"] = signal_id

        return self._get_investigation_log_queries_matching_signal_endpoint.call_with_http_info(**kwargs)

    def get_matching_signals(
        self,
        event_id: str,
        track: str,
    ) -> MatchingSignalsResponse:
        """Get signals matching an event.

        Returns the list of security signals that match a given event on the given track.

        :param event_id: The ID of the event to find matching signals for.
        :type event_id: str
        :param track: The product track that the event belongs to.
        :type track: str
        :rtype: MatchingSignalsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["event_id"] = event_id

        kwargs["track"] = track

        return self._get_matching_signals_endpoint.call_with_http_info(**kwargs)

    def get_remediation_group(
        self,
        remediation_group_id: str,
    ) -> GetRemediationGroupResponse:
        """Get a remediation group.

        Get a remediation group of your organization. A remediation group gathers the security findings that one
        change fixes, such as updating a package in a repository or upgrading an image.

        The group has the same attributes as in a search, with these differences:

        * The group's case is always added to ``included``.
        * Its owner lists list up to 100 owners instead of 5.
        * When the group has no open findings left, its counts and its kind object cover its auto-closed findings.
        * When the group has no findings left, open or auto-closed, but has a case, it is returned with zero counts.
          Its kind object has zero counts and no ``target_version``.
        * When the group has neither findings nor a case, the request returns 404.

        This endpoint requires the ``cases_read`` permission and one of the permissions listed below.

        :param remediation_group_id: ID of the remediation group, the ``id`` that the search remediation groups endpoint returns in ``data[].id``.
            Treat it as an opaque string.
        :type remediation_group_id: str
        :rtype: GetRemediationGroupResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["remediation_group_id"] = remediation_group_id

        return self._get_remediation_group_endpoint.call_with_http_info(**kwargs)

    def get_rule_version_history(
        self,
        rule_id: str,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> GetRuleVersionHistoryResponse:
        """Get a rule's version history.

        Get a rule's version history.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :param page_size: Number of items to return per page. The maximum allowed value is 100.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :rtype: GetRuleVersionHistoryResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._get_rule_version_history_endpoint.call_with_http_info(**kwargs)

    def get_security_filter(
        self,
        security_filter_id: str,
    ) -> SecurityFilterResponse:
        """Get a security filter.

        Get the details of a specific security filter.

        See the `security filter guide <https://docs.datadoghq.com/security_platform/guide/how-to-setup-security-filters-using-security-monitoring-api/>`_
        for more examples.

        :param security_filter_id: The ID of the security filter.
        :type security_filter_id: str
        :rtype: SecurityFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["security_filter_id"] = security_filter_id

        return self._get_security_filter_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_critical_asset(
        self,
        critical_asset_id: str,
    ) -> SecurityMonitoringCriticalAssetResponse:
        """Get a critical asset.

        Get the details of a specific dynamic severity rule (previously called critical assets).

        :param critical_asset_id: The ID of the critical asset.
        :type critical_asset_id: str
        :rtype: SecurityMonitoringCriticalAssetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["critical_asset_id"] = critical_asset_id

        return self._get_security_monitoring_critical_asset_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_dataset(
        self,
        dataset_id: str,
    ) -> SecurityMonitoringDatasetResponse:
        """Get a dataset.

        Get the current version of a Cloud SIEM dataset by ID.

        :param dataset_id: The UUID of the dataset.
        :type dataset_id: str
        :rtype: SecurityMonitoringDatasetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["dataset_id"] = dataset_id

        return self._get_security_monitoring_dataset_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_dataset_by_version(
        self,
        dataset_id: str,
        version: int,
    ) -> SecurityMonitoringDatasetResponse:
        """Get a dataset at a specific version.

        Retrieve a specific historical version of a Cloud SIEM dataset.

        :param dataset_id: The UUID of the dataset.
        :type dataset_id: str
        :param version: The version number of the dataset to retrieve.
        :type version: int
        :rtype: SecurityMonitoringDatasetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["dataset_id"] = dataset_id

        kwargs["version"] = version

        return self._get_security_monitoring_dataset_by_version_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_dataset_version_history(
        self,
        dataset_id: str,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> SecurityMonitoringDatasetVersionHistoryResponse:
        """Get the version history of a dataset.

        Retrieve the version history of a Cloud SIEM dataset, including the changes made at each version.

        :param dataset_id: The UUID of the dataset.
        :type dataset_id: str
        :param page_size: Size for a given page. The maximum allowed value is 100.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :rtype: SecurityMonitoringDatasetVersionHistoryResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["dataset_id"] = dataset_id

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._get_security_monitoring_dataset_version_history_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_histsignal(
        self,
        histsignal_id: str,
    ) -> SecurityMonitoringSignalResponse:
        """Get a hist signal's details.

        Get a hist signal's details.

        :param histsignal_id: The ID of the historical signal.
        :type histsignal_id: str
        :rtype: SecurityMonitoringSignalResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["histsignal_id"] = histsignal_id

        return self._get_security_monitoring_histsignal_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_histsignals_by_job_id(
        self,
        job_id: str,
        *,
        filter_query: Union[str, UnsetType] = unset,
        filter_from: Union[datetime, UnsetType] = unset,
        filter_to: Union[datetime, UnsetType] = unset,
        sort: Union[SecurityMonitoringSignalsSort, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> SecurityMonitoringSignalsListResponse:
        """Get a job's hist signals.

        Get a job's hist signals.

        :param job_id: The ID of the job.
        :type job_id: str
        :param filter_query: The search query for security signals.
        :type filter_query: str, optional
        :param filter_from: The minimum timestamp for requested security signals.
        :type filter_from: datetime, optional
        :param filter_to: The maximum timestamp for requested security signals.
        :type filter_to: datetime, optional
        :param sort: The order of the security signals in results.
        :type sort: SecurityMonitoringSignalsSort, optional
        :param page_cursor: A list of results using the cursor provided in the previous query.
        :type page_cursor: str, optional
        :param page_limit: The maximum number of security signals in the response.
        :type page_limit: int, optional
        :rtype: SecurityMonitoringSignalsListResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["job_id"] = job_id

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_from is not unset:
            kwargs["filter_from"] = filter_from

        if filter_to is not unset:
            kwargs["filter_to"] = filter_to

        if sort is not unset:
            kwargs["sort"] = sort

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        return self._get_security_monitoring_histsignals_by_job_id_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_integration_config(
        self,
        integration_config_id: str,
    ) -> SecurityMonitoringIntegrationConfigResponse:
        """Get an entity context sync configuration.

        Get the details of a specific entity context sync configuration.

        :param integration_config_id: The ID of the entity context sync configuration.
        :type integration_config_id: str
        :rtype: SecurityMonitoringIntegrationConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["integration_config_id"] = integration_config_id

        return self._get_security_monitoring_integration_config_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_rule(
        self,
        rule_id: str,
    ) -> SecurityMonitoringRuleResponse:
        """Get a rule's details.

        Get a rule's details.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :rtype: SecurityMonitoringRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_monitoring_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_rule_proposal(
        self,
        proposal_id: UUID,
    ) -> SecurityMonitoringRuleProposalResponse:
        """Get a rule proposal.

        Get the status of a rule proposal started with the start-a-rule-proposal endpoint.
        While the status is ``pending`` or ``in_progress`` , the proposed rule is still being
        generated. Poll this endpoint again later. If the status is ``completed`` , the response's ``rule`` field contains
        the proposed Cloud SIEM detection rule. If the status is ``failed`` , the response's ``error`` field contains
        the reason a rule could not be generated.

        This endpoint does not create or modify any detection rules in Cloud SIEM. To create the
        proposed rule, use the create-a-detection-rule endpoint.

        :param proposal_id: The ID of the rule proposal, returned by the start a rule proposal endpoint.
        :type proposal_id: UUID
        :rtype: SecurityMonitoringRuleProposalResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["proposal_id"] = proposal_id

        return self._get_security_monitoring_rule_proposal_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_signal(
        self,
        signal_id: str,
    ) -> SecurityMonitoringSignalResponse:
        """Get a signal's details.

        Get a signal's details.

        :param signal_id: The ID of the signal.
        :type signal_id: str
        :rtype: SecurityMonitoringSignalResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["signal_id"] = signal_id

        return self._get_security_monitoring_signal_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_suppression(
        self,
        suppression_id: str,
    ) -> SecurityMonitoringSuppressionResponse:
        """Get a suppression rule.

        Get the details of a specific suppression rule.

        :param suppression_id: The ID of the suppression rule
        :type suppression_id: str
        :rtype: SecurityMonitoringSuppressionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["suppression_id"] = suppression_id

        return self._get_security_monitoring_suppression_endpoint.call_with_http_info(**kwargs)

    def get_signal_entities(
        self,
        signal_id: str,
        *,
        limit: Union[int, UnsetType] = unset,
    ) -> SignalEntitiesResponse:
        """Get entities related to a signal.

        Get the list of entities related to a security signal, captured at the signal's timestamp.

        :param signal_id: The ID of the signal.
        :type signal_id: str
        :param limit: The maximum number of entities to return.
        :type limit: int, optional
        :rtype: SignalEntitiesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["signal_id"] = signal_id

        if limit is not unset:
            kwargs["limit"] = limit

        return self._get_signal_entities_endpoint.call_with_http_info(**kwargs)

    def get_signal_notification_rule(
        self,
        id: str,
    ) -> NotificationRuleResponse:
        """Get details of a signal-based notification rule.

        Get the details of a notification rule for security signals.
        Get the rule ``id`` from ``GetSignalNotificationRules``.
        Returns 404 when the rule's ``trigger_source`` is ``security_findings`` ; read that rule with
        ``GetVulnerabilityNotificationRule`` instead.

        :param id: ID of the notification rule, as returned in ``data[].id`` by ``GetSignalNotificationRules``.
        :type id: str
        :rtype: NotificationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._get_signal_notification_rule_endpoint.call_with_http_info(**kwargs)

    def get_signal_notification_rules(
        self,
    ) -> NotificationRulesListResponse:
        """Get the list of signal-based notification rules.

        Returns the list of notification rules for security signals.
        A signal-based notification rule sends a notification to its ``targets`` when a security signal matches its
        selectors (rule types, severities, and query), so you don't have to set up notifications on each detection rule.
        Use the signal routes for rules whose ``trigger_source`` is ``security_signals``. For rules on security findings,
        such as vulnerabilities and misconfigurations ( ``trigger_source`` ``security_findings`` ), use
        ``GetVulnerabilityNotificationRules``.
        This route only returns rules whose ``trigger_source`` is ``security_signals``. The response isn't paginated: it
        contains every such rule in the organization, and the route takes no paging parameters.

        :rtype: NotificationRulesListResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_signal_notification_rules_endpoint.call_with_http_info(**kwargs)

    def get_single_entity_context(
        self,
        id: str,
        *,
        entity_type: Union[EntityContextEntityType, UnsetType] = unset,
        _from: Union[str, UnsetType] = unset,
        to: Union[str, UnsetType] = unset,
        as_of: Union[str, UnsetType] = unset,
    ) -> SingleEntityContextResponse:
        """Get a single entity context.

        Get a single entity from the Cloud SIEM entity context store by its identifier, returning the historical
        revisions of the entity in the requested time range. The endpoint can either return revisions across an
        interval ( ``from`` / ``to`` ) or the snapshot of the entity at a single point in time ( ``as_of`` ); the two modes
        are mutually exclusive.

        :param id: The unique identifier of the entity to retrieve.
        :type id: str
        :param entity_type: The type of entity to retrieve. Only ``siem_entity_identity`` is currently supported.
            Defaults to ``siem_entity_identity``.
        :type entity_type: EntityContextEntityType, optional
        :param _from: The start of the time range to query, as an RFC3339 timestamp or a relative time (for example, ``now-7d`` ).
            Defaults to ``now-7d``. Ignored when ``as_of`` is set.
        :type _from: str, optional
        :param to: The end of the time range to query, as an RFC3339 timestamp or a relative time (for example, ``now`` ).
            Defaults to ``now``. Ignored when ``as_of`` is set.
        :type to: str, optional
        :param as_of: A point in time at which to query the entity revisions, as an RFC3339 timestamp, a Unix timestamp
            (in seconds), or a relative time (for example, ``now-1d`` ). When set, ``from`` and ``to`` are ignored.
            Cannot be combined with custom ``from`` / ``to`` values.
        :type as_of: str, optional
        :rtype: SingleEntityContextResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        if entity_type is not unset:
            kwargs["entity_type"] = entity_type

        if _from is not unset:
            kwargs["_from"] = _from

        if to is not unset:
            kwargs["to"] = to

        if as_of is not unset:
            kwargs["as_of"] = as_of

        return self._get_single_entity_context_endpoint.call_with_http_info(**kwargs)

    def get_suggested_actions_matching_signal(
        self,
        signal_id: str,
    ) -> SecurityMonitoringSignalSuggestedActionsResponse:
        """Get suggested actions for a signal.

        Get the list of suggested actions for a given security signal.

        :param signal_id: The ID of the signal.
        :type signal_id: str
        :rtype: SecurityMonitoringSignalSuggestedActionsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["signal_id"] = signal_id

        return self._get_suggested_actions_matching_signal_endpoint.call_with_http_info(**kwargs)

    def get_suppressions_affecting_future_rule(
        self,
        body: Union[
            SecurityMonitoringRuleCreatePayload,
            SecurityMonitoringStandardRuleCreatePayload,
            SecurityMonitoringSignalRuleCreatePayload,
            CloudConfigurationRuleCreatePayload,
        ],
    ) -> SecurityMonitoringSuppressionsResponse:
        """Get suppressions affecting future rule.

        Get the list of suppressions that would affect a rule.

        :type body: SecurityMonitoringRuleCreatePayload
        :rtype: SecurityMonitoringSuppressionsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._get_suppressions_affecting_future_rule_endpoint.call_with_http_info(**kwargs)

    def get_suppressions_affecting_rule(
        self,
        rule_id: str,
    ) -> SecurityMonitoringSuppressionsResponse:
        """Get suppressions affecting a specific rule.

        Get the list of suppressions that affect a specific existing rule by its ID.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :rtype: SecurityMonitoringSuppressionsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_suppressions_affecting_rule_endpoint.call_with_http_info(**kwargs)

    def get_suppression_version_history(
        self,
        suppression_id: str,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> GetSuppressionVersionHistoryResponse:
        """Get a suppression's version history.

        Get a suppression's version history.

        :param suppression_id: The ID of the suppression rule
        :type suppression_id: str
        :param page_size: Number of items to return per page. The maximum allowed value is 100.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :rtype: GetSuppressionVersionHistoryResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["suppression_id"] = suppression_id

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._get_suppression_version_history_endpoint.call_with_http_info(**kwargs)

    def get_vulnerability_notification_rule(
        self,
        id: str,
    ) -> NotificationRuleResponse:
        """Get details of a vulnerability notification rule.

        Get the details of a notification rule for security findings.
        Get the rule ``id`` from ``GetVulnerabilityNotificationRules``.
        Returns 404 when the rule's ``trigger_source`` is ``security_signals`` ; read that rule with
        ``GetSignalNotificationRule`` instead.

        :param id: ID of the notification rule, as returned in ``data[].id`` by ``GetVulnerabilityNotificationRules``.
        :type id: str
        :rtype: NotificationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._get_vulnerability_notification_rule_endpoint.call_with_http_info(**kwargs)

    def get_vulnerability_notification_rules(
        self,
    ) -> NotificationRulesListResponse:
        """Get the list of vulnerability notification rules.

        Returns the list of notification rules for security findings.
        A finding-based notification rule sends a notification to its ``targets`` when a security finding, such as a
        vulnerability or a misconfiguration, matches its selectors (rule types, severities, and query). It can group
        notifications over a ``time_aggregation`` window.
        Use the finding routes (under ``/api/v2/security/vulnerabilities/`` ) for rules whose ``trigger_source`` is
        ``security_findings``. For rules on security
        signals ( ``trigger_source`` ``security_signals`` ), use ``GetSignalNotificationRules``.
        This route only returns rules whose ``trigger_source`` is ``security_findings``. The response isn't paginated: it
        contains every such rule in the organization, and the route takes no paging parameters.

        :rtype: NotificationRulesListResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_vulnerability_notification_rules_endpoint.call_with_http_info(**kwargs)

    def list_historical_jobs(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
    ) -> ListHistoricalJobsResponse:
        """List historical jobs.

        List historical jobs.

        :param page_size: Number of items to return per page. The maximum allowed value is 100.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :param sort: The order of the jobs in results.
        :type sort: str, optional
        :param filter_query: Query used to filter items from the fetched list.
        :type filter_query: str, optional
        :rtype: ListHistoricalJobsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if sort is not unset:
            kwargs["sort"] = sort

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        return self._list_historical_jobs_endpoint.call_with_http_info(**kwargs)

    def list_indicators_of_compromise(
        self,
        *,
        limit: Union[int, UnsetType] = unset,
        offset: Union[int, UnsetType] = unset,
        query: Union[str, UnsetType] = unset,
        sort_column: Union[str, UnsetType] = unset,
        sort_order: Union[str, UnsetType] = unset,
        ocsf: Union[bool, UnsetType] = unset,
        worked_by: Union[str, UnsetType] = unset,
        triage_state: Union[IoCTriageState, UnsetType] = unset,
    ) -> IoCExplorerListResponse:
        """List indicators of compromise.

        Get a list of indicators of compromise (IoCs) matching the specified filters.

        :param limit: Number of results per page.
        :type limit: int, optional
        :param offset: Pagination offset.
        :type offset: int, optional
        :param query: Search/filter query (supports field:value syntax).
        :type query: str, optional
        :param sort_column: Sort column: score, first_seen_ts_epoch, last_seen_ts_epoch, indicator, indicator_type, signal_count, log_count, category, as_type.
        :type sort_column: str, optional
        :param sort_order: Sort order: asc or desc.
        :type sort_order: str, optional
        :param ocsf: When true, return only OCSF field-based matches. When false, return regex/message-based matches.
        :type ocsf: bool, optional
        :param worked_by: Filter indicators whose triage state was updated by a specific user identified by their handle.
        :type worked_by: str, optional
        :param triage_state: Filter by triage state.
        :type triage_state: IoCTriageState, optional
        :rtype: IoCExplorerListResponse
        """
        kwargs: Dict[str, Any] = {}
        if limit is not unset:
            kwargs["limit"] = limit

        if offset is not unset:
            kwargs["offset"] = offset

        if query is not unset:
            kwargs["query"] = query

        if sort_column is not unset:
            kwargs["sort_column"] = sort_column

        if sort_order is not unset:
            kwargs["sort_order"] = sort_order

        if ocsf is not unset:
            kwargs["ocsf"] = ocsf

        if worked_by is not unset:
            kwargs["worked_by"] = worked_by

        if triage_state is not unset:
            kwargs["triage_state"] = triage_state

        return self._list_indicators_of_compromise_endpoint.call_with_http_info(**kwargs)

    def list_sample_log_generation_subscriptions(
        self,
        *,
        status: Union[SampleLogGenerationSubscriptionsStatusFilter, UnsetType] = unset,
        start_timestamp: Union[datetime, UnsetType] = unset,
        end_timestamp: Union[datetime, UnsetType] = unset,
    ) -> SampleLogGenerationSubscriptionsResponse:
        """Get sample log generation subscriptions.

        Get the sample log generation subscriptions for the organization.
        Sample log generation injects representative example logs for a given Cloud SIEM content pack into the Logs platform,
        which can be used to test detection rules without onboarding the underlying integration first.

        **Availability** : this endpoint is restricted to Cloud SIEM trial organizations on an eligible
        pricing model. Other organizations receive a ``403 Forbidden`` (non-trial orgs) or a ``400 Bad Request``
        (feature disabled), and legacy pricing tiers receive a response with ``status: not_available``.

        :param status: Filter the subscriptions by status. Use ``active`` to return only currently active
            subscriptions, or ``all`` to return every subscription including expired ones.
            Ignored when ``start_timestamp`` is provided. Defaults to ``active``.
        :type status: SampleLogGenerationSubscriptionsStatusFilter, optional
        :param start_timestamp: The start of the time range, as an RFC3339 timestamp. When provided, the response includes
            every subscription that was active at any point in ``[start_timestamp, end_timestamp]`` ,
            and the ``status`` filter is ignored.
        :type start_timestamp: datetime, optional
        :param end_timestamp: The end of the time range, as an RFC3339 timestamp. Ignored unless ``start_timestamp`` is set.
            Defaults to the current time when ``start_timestamp`` is provided.
        :type end_timestamp: datetime, optional
        :rtype: SampleLogGenerationSubscriptionsResponse
        """
        kwargs: Dict[str, Any] = {}
        if status is not unset:
            kwargs["status"] = status

        if start_timestamp is not unset:
            kwargs["start_timestamp"] = start_timestamp

        if end_timestamp is not unset:
            kwargs["end_timestamp"] = end_timestamp

        return self._list_sample_log_generation_subscriptions_endpoint.call_with_http_info(**kwargs)

    def list_security_filters(
        self,
    ) -> SecurityFiltersResponse:
        """Get all security filters.

        Get the list of configured security filters with their definitions.

        :rtype: SecurityFiltersResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_security_filters_endpoint.call_with_http_info(**kwargs)

    def list_security_filter_versions(
        self,
    ) -> SecurityFilterVersionsResponse:
        """Get the version history of security filters.

        Get the configured security filters at each historical version of the configuration.
        Each entry in the response represents the set of all security filters at a given version,
        ordered from the most recent version to the oldest.

        :rtype: SecurityFilterVersionsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_security_filter_versions_endpoint.call_with_http_info(**kwargs)

    def list_security_monitoring_batch_migration_resources(
        self,
        batch_id: UUID,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
    ) -> SecurityMonitoringBatchMigrationResourcesListResponse:
        """List batch migration resources.

        List the resources of a batch migration, including the input of each source rule and,
        once translated, the proposed Cloud SIEM detection rule in ``output``.

        :param batch_id: The UUID of the batch migration.
        :type batch_id: UUID
        :param page_size: Size for a given page. The maximum allowed value is 500.
        :type page_size: int, optional
        :param page_number: Specific page number to return, starting at 1.
        :type page_number: int, optional
        :param filter_query: A search query in Datadog search syntax to filter resources, such as
            ``status:completed``. Filterable attributes are ``id`` , ``name`` , ``description`` , ``inputType`` ,
            ``status`` , ``input`` , ``createdBy`` , and ``lastUpdatedBy``. Free text matches the resource name.
        :type filter_query: str, optional
        :rtype: SecurityMonitoringBatchMigrationResourcesListResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["batch_id"] = batch_id

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        return self._list_security_monitoring_batch_migration_resources_endpoint.call_with_http_info(**kwargs)

    def list_security_monitoring_batch_migrations(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
    ) -> SecurityMonitoringBatchMigrationsListResponse:
        """List batch migrations.

        List the batch migrations of your organization. A batch migration groups detection
        rules from another SIEM that the Datadog Detection Agent translates into Cloud SIEM
        detection rules. To retrieve a single batch migration, filter by its ID with
        ``filter[query]=id:<batch_id>``. Poll this endpoint to follow the progress of a batch
        migration through its ``status`` and ``resourceStatusCounts``.

        :param page_size: Size for a given page. The maximum allowed value is 500.
        :type page_size: int, optional
        :param page_number: Specific page number to return, starting at 1.
        :type page_number: int, optional
        :param filter_query: A search query in Datadog search syntax to filter batch migrations, such as
            ``status:completed``. Filterable attributes are ``id`` , ``name`` , ``description`` , ``status`` ,
            ``createdBy`` , and ``lastUpdatedBy``. Free text matches the batch migration name.
        :type filter_query: str, optional
        :rtype: SecurityMonitoringBatchMigrationsListResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        return self._list_security_monitoring_batch_migrations_endpoint.call_with_http_info(**kwargs)

    def list_security_monitoring_critical_assets(
        self,
    ) -> SecurityMonitoringCriticalAssetsResponse:
        """Get all critical assets.

        Get the list of all dynamic severity rules (previously called critical assets).

        :rtype: SecurityMonitoringCriticalAssetsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_security_monitoring_critical_assets_endpoint.call_with_http_info(**kwargs)

    def list_security_monitoring_datasets(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
    ) -> SecurityMonitoringDatasetsListResponse:
        """List datasets.

        List all Cloud SIEM datasets available to the organization, including both
        customer-defined datasets and Datadog out-of-the-box datasets.

        :param page_size: Size for a given page. The maximum allowed value is 100.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :param sort: Attribute used to sort datasets. Prefix with ``-`` to sort in descending order.
        :type sort: str, optional
        :param filter_query: A search query to filter datasets by name or description.
        :type filter_query: str, optional
        :rtype: SecurityMonitoringDatasetsListResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if sort is not unset:
            kwargs["sort"] = sort

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        return self._list_security_monitoring_datasets_endpoint.call_with_http_info(**kwargs)

    def list_security_monitoring_histsignals(
        self,
        *,
        filter_query: Union[str, UnsetType] = unset,
        filter_from: Union[datetime, UnsetType] = unset,
        filter_to: Union[datetime, UnsetType] = unset,
        sort: Union[SecurityMonitoringSignalsSort, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> SecurityMonitoringSignalsListResponse:
        """List hist signals.

        List hist signals.

        :param filter_query: The search query for security signals.
        :type filter_query: str, optional
        :param filter_from: The minimum timestamp for requested security signals.
        :type filter_from: datetime, optional
        :param filter_to: The maximum timestamp for requested security signals.
        :type filter_to: datetime, optional
        :param sort: The order of the security signals in results.
        :type sort: SecurityMonitoringSignalsSort, optional
        :param page_cursor: A list of results using the cursor provided in the previous query.
        :type page_cursor: str, optional
        :param page_limit: The maximum number of security signals in the response.
        :type page_limit: int, optional
        :rtype: SecurityMonitoringSignalsListResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_from is not unset:
            kwargs["filter_from"] = filter_from

        if filter_to is not unset:
            kwargs["filter_to"] = filter_to

        if sort is not unset:
            kwargs["sort"] = sort

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        return self._list_security_monitoring_histsignals_endpoint.call_with_http_info(**kwargs)

    def list_security_monitoring_integration_configs(
        self,
        *,
        filter_integration_type: Union[SecurityMonitoringIntegrationType, UnsetType] = unset,
    ) -> SecurityMonitoringIntegrationConfigsResponse:
        """List entity context sync configurations.

        List the entity context sync configurations for Cloud SIEM. Each configuration connects Cloud SIEM
        to an external source that provides entities (for example, users from an identity provider) for use
        in signals and the entity explorer.

        :param filter_integration_type: Filter the entity context sync configurations by source type.
        :type filter_integration_type: SecurityMonitoringIntegrationType, optional
        :rtype: SecurityMonitoringIntegrationConfigsResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_integration_type is not unset:
            kwargs["filter_integration_type"] = filter_integration_type

        return self._list_security_monitoring_integration_configs_endpoint.call_with_http_info(**kwargs)

    def list_security_monitoring_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        query: Union[str, UnsetType] = unset,
        sort: Union[SecurityMonitoringRuleSort, UnsetType] = unset,
    ) -> SecurityMonitoringListRulesResponse:
        """List rules.

        List rules.

        :param page_size: Number of items to return per page. The maximum allowed value is 100.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :param query: A search query to filter security rules. You can filter by attributes such as ``type`` , ``source`` , ``tags``.
        :type query: str, optional
        :param sort: Attribute used to sort rules. Prefix with ``-`` to sort in descending order.
        :type sort: SecurityMonitoringRuleSort, optional
        :rtype: SecurityMonitoringListRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if query is not unset:
            kwargs["query"] = query

        if sort is not unset:
            kwargs["sort"] = sort

        return self._list_security_monitoring_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_monitoring_signals(
        self,
        *,
        filter_query: Union[str, UnsetType] = unset,
        filter_from: Union[datetime, UnsetType] = unset,
        filter_to: Union[datetime, UnsetType] = unset,
        sort: Union[SecurityMonitoringSignalsSort, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> SecurityMonitoringSignalsListResponse:
        """Get a quick list of security signals.

        The list endpoint returns security signals that match a search query.
        Both this endpoint and the POST endpoint can be used interchangeably when listing
        security signals.

        :param filter_query: The search query for security signals.
        :type filter_query: str, optional
        :param filter_from: The minimum timestamp for requested security signals.
        :type filter_from: datetime, optional
        :param filter_to: The maximum timestamp for requested security signals.
        :type filter_to: datetime, optional
        :param sort: The order of the security signals in results.
        :type sort: SecurityMonitoringSignalsSort, optional
        :param page_cursor: A list of results using the cursor provided in the previous query.
        :type page_cursor: str, optional
        :param page_limit: The maximum number of security signals in the response.
        :type page_limit: int, optional
        :rtype: SecurityMonitoringSignalsListResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_from is not unset:
            kwargs["filter_from"] = filter_from

        if filter_to is not unset:
            kwargs["filter_to"] = filter_to

        if sort is not unset:
            kwargs["sort"] = sort

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        return self._list_security_monitoring_signals_endpoint.call_with_http_info(**kwargs)

    def list_security_monitoring_signals_with_pagination(
        self,
        *,
        filter_query: Union[str, UnsetType] = unset,
        filter_from: Union[datetime, UnsetType] = unset,
        filter_to: Union[datetime, UnsetType] = unset,
        sort: Union[SecurityMonitoringSignalsSort, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> collections.abc.Iterable[SecurityMonitoringSignal]:
        """Get a quick list of security signals.

        Provide a paginated version of :meth:`list_security_monitoring_signals`, returning all items.

        :param filter_query: The search query for security signals.
        :type filter_query: str, optional
        :param filter_from: The minimum timestamp for requested security signals.
        :type filter_from: datetime, optional
        :param filter_to: The maximum timestamp for requested security signals.
        :type filter_to: datetime, optional
        :param sort: The order of the security signals in results.
        :type sort: SecurityMonitoringSignalsSort, optional
        :param page_cursor: A list of results using the cursor provided in the previous query.
        :type page_cursor: str, optional
        :param page_limit: The maximum number of security signals in the response.
        :type page_limit: int, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[SecurityMonitoringSignal]
        """
        kwargs: Dict[str, Any] = {}
        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_from is not unset:
            kwargs["filter_from"] = filter_from

        if filter_to is not unset:
            kwargs["filter_to"] = filter_to

        if sort is not unset:
            kwargs["sort"] = sort

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        local_page_size = get_attribute_from_path(kwargs, "page_limit", 10)
        endpoint = self._list_security_monitoring_signals_endpoint
        set_attribute_from_path(kwargs, "page_limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "page_cursor",
            "cursor_path": "meta.page.after",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_security_monitoring_suppressions(
        self,
        *,
        query: Union[str, UnsetType] = unset,
        sort: Union[SecurityMonitoringSuppressionSort, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> SecurityMonitoringPaginatedSuppressionsResponse:
        """Get all suppression rules.

        Get the list of all suppression rules.

        :param query: Query string.
        :type query: str, optional
        :param sort: Attribute used to sort the list of suppression rules. Prefix with ``-`` to sort in descending order.
        :type sort: SecurityMonitoringSuppressionSort, optional
        :param page_size: Size for a given page. Use ``-1`` to return all items.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :rtype: SecurityMonitoringPaginatedSuppressionsResponse
        """
        kwargs: Dict[str, Any] = {}
        if query is not unset:
            kwargs["query"] = query

        if sort is not unset:
            kwargs["sort"] = sort

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_monitoring_suppressions_endpoint.call_with_http_info(**kwargs)

    def patch_signal_notification_rule(
        self,
        id: str,
        body: PatchNotificationRuleParameters,
    ) -> NotificationRuleResponse:
        """Patch a signal-based notification rule.

        Partially update the notification rule. All fields except ``version`` are optional; if a field is not provided,
        it is not updated. Give at least one field to change.
        Get the rule ``id`` from ``GetSignalNotificationRules`` , then read the rule with ``GetSignalNotificationRule``
        and send its current ``version``. The ``version`` is incremented each time the rule is modified.
        A ``version`` that isn't the current one returns 409: fetch the rule again and retry.
        A missing or ``0`` ``version`` is rejected.
        If you send ``selectors`` , it must include ``trigger_source`` , and every entry in ``selectors.rule_types`` must
        match that trigger source (give at least one). For ``security_findings`` , the rule types are
        ``application_code_vulnerability`` , ``application_library_vulnerability`` , ``attack_path`` ,
        ``container_image_vulnerability`` , ``identity_risk`` , ``misconfiguration`` , ``api_security`` , ``host_vulnerability`` ,
        ``iac_misconfiguration`` , ``sast_vulnerability`` , ``secret_vulnerability`` , ``workload_activity`` , ``sensitive_data`` ,
        and ``serverless_function_code_vulnerability``.
        For ``security_signals`` , they are ``application_security`` , ``log_detection`` , ``workload_security`` , and
        ``signal_correlation``.
        Changing ``trigger_source`` moves the rule to the other family's routes, and the change counts toward that
        family's limit of 1,000 rules.
        ``selectors.severities`` accepts ``critical`` , ``high`` , ``medium`` , ``low`` , and ``info`` ; ``unknown`` is rejected.
        ``selectors.query`` is at most 6,000 characters. Finding-based rules can't filter on attributes in the
        ``@workflow`` or ``@_dd`` namespaces, on ``@status`` , or on ``@compliance.evaluation``.
        Each entry in ``targets`` is a handle that starts with ``@`` , such as an email address
        ( ``@john.doe@email.com`` ) or an integration handle ( ``@slack-<VALUES>`` ); see ``targets``.
        Trial organizations can't use email address targets: the request returns 400.

        :param id: ID of the notification rule, as returned in ``data[].id`` by ``GetSignalNotificationRules``.
        :type id: str
        :type body: PatchNotificationRuleParameters
        :rtype: NotificationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        kwargs["body"] = body

        return self._patch_signal_notification_rule_endpoint.call_with_http_info(**kwargs)

    def patch_vulnerability_notification_rule(
        self,
        id: str,
        body: PatchNotificationRuleParameters,
    ) -> NotificationRuleResponse:
        """Patch a vulnerability-based notification rule.

        Partially update the notification rule. All fields except ``version`` are optional; if a field is not provided,
        it is not updated. Give at least one field to change.
        Get the rule ``id`` from ``GetVulnerabilityNotificationRules`` , then read the rule with
        ``GetVulnerabilityNotificationRule`` and send its current ``version``. The ``version`` is incremented each time
        the rule is modified. A ``version`` that isn't the current one returns 409: fetch the rule again and retry.
        A missing or ``0`` ``version`` is rejected.
        If you send ``selectors`` , it must include ``trigger_source`` , and every entry in ``selectors.rule_types`` must
        match that trigger source (give at least one). For ``security_findings`` , the rule types are
        ``application_code_vulnerability`` , ``application_library_vulnerability`` , ``attack_path`` ,
        ``container_image_vulnerability`` , ``identity_risk`` , ``misconfiguration`` , ``api_security`` , ``host_vulnerability`` ,
        ``iac_misconfiguration`` , ``sast_vulnerability`` , ``secret_vulnerability`` , ``workload_activity`` , ``sensitive_data`` ,
        and ``serverless_function_code_vulnerability``.
        For ``security_signals`` , they are ``application_security`` , ``log_detection`` , ``workload_security`` , and
        ``signal_correlation``.
        Changing ``trigger_source`` moves the rule to the other family's routes, and the change counts toward that
        family's limit of 1,000 rules.
        ``selectors.severities`` accepts ``critical`` , ``high`` , ``medium`` , ``low`` , and ``info`` ; ``unknown`` is rejected.
        ``selectors.query`` is at most 6,000 characters. Finding-based rules can't filter on attributes in the
        ``@workflow`` or ``@_dd`` namespaces, on ``@status`` , or on ``@compliance.evaluation``.
        Each entry in ``targets`` is a handle that starts with ``@`` , such as an email address
        ( ``@john.doe@email.com`` ) or an integration handle ( ``@slack-<VALUES>`` ); see ``targets``.
        Trial organizations can't use email address targets: the request returns 400.

        :param id: ID of the notification rule, as returned in ``data[].id`` by ``GetVulnerabilityNotificationRules``.
        :type id: str
        :type body: PatchNotificationRuleParameters
        :rtype: NotificationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        kwargs["body"] = body

        return self._patch_vulnerability_notification_rule_endpoint.call_with_http_info(**kwargs)

    def publish_security_monitoring_batch_migration(
        self,
        batch_id: UUID,
        body: SecurityMonitoringBatchMigrationPublishRequest,
    ) -> SecurityMonitoringBatchMigrationPublishResponse:
        """Publish a batch migration.

        Create a Cloud SIEM detection rule from the ``output`` of each selected ``completed``
        resource of a batch migration. Completed resources can be published while the rest of
        the batch migration is still being translated. When ``resourceIds`` is omitted or empty,
        every ``completed`` resource is published. Published rules are created disabled.

        Every requested resource must be publishable: ``completed`` , or left in ``publishing`` for
        more than one minute after an uncertain result. Otherwise, the request returns
        ``409 Conflict`` and nothing is published. Already published resources are not publishable.

        The response reports the outcome of each resource, and some resources can be published
        while others fail. A ``failed`` result that contains a ``ruleId`` means the rule was created:
        do not retry that resource. Publishing a rule with a ``block_ip`` or ``block_user`` action
        requires the ``appsec_protect_write`` permission.

        :param batch_id: The UUID of the batch migration.
        :type batch_id: UUID
        :type body: SecurityMonitoringBatchMigrationPublishRequest
        :rtype: SecurityMonitoringBatchMigrationPublishResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["batch_id"] = batch_id

        kwargs["body"] = body

        return self._publish_security_monitoring_batch_migration_endpoint.call_with_http_info(**kwargs)

    def restore_security_monitoring_rule(
        self,
        rule_id: str,
        version: int,
    ) -> SecurityMonitoringRuleResponse:
        """Restore a rule to a historical version.

        Restores a custom detection rule to a previously saved historical version.
        Only custom rules can be restored. Default and partner rules return 400.
        The restore creates a new version entry; it does not overwrite history.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :param version: The historical version number of the rule.
        :type version: int
        :rtype: SecurityMonitoringRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["version"] = version

        return self._restore_security_monitoring_rule_endpoint.call_with_http_info(**kwargs)

    def run_historical_job(
        self,
        body: RunHistoricalJobRequest,
    ) -> JobCreateResponse:
        """Run a historical job.

        Run a historical job.

        :type body: RunHistoricalJobRequest
        :rtype: JobCreateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._run_historical_job_endpoint.call_with_http_info(**kwargs)

    def search_remediation_groups(
        self,
        *,
        filter_finding_type: Union[List[RemediationGroupFindingType], UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        filter_status: Union[List[RemediationGroupStatus], UnsetType] = unset,
        filter_assignee_id: Union[List[str], UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        include: Union[RemediationGroupInclude, UnsetType] = unset,
    ) -> SearchRemediationGroupsResponse:
        """Search remediation groups.

        Search the remediation groups of your organization. A remediation group gathers the open security findings
        that one change fixes, such as updating a package in a repository or upgrading an image.

        Each group comes from a grouping definition, which sets the finding type it covers and the remediation kind
        object the group returns:

        .. list-table::
           :header-rows: 1

           * - Grouping definition
             - Finding type
             - Remediation kind object
           * - ``sca.package_update``
             - ``library_vulnerability``
             - ``package_update``
           * - ``cloudvm.image_update``
             - ``host_and_container_vulnerability``
             - ``image_update``

        Groups are computed from the attributes of security findings, described in the
        `security findings schema <https://docs.datadoghq.com/security/guide/findings-schema/>`_. The description of
        each remediation kind object lists the findings its grouping definition reads and the attribute each field
        comes from.

        For a closed group with no open findings, the counts and query cover its auto-closed findings.

        In addition to one of the permissions listed below, this endpoint requires the ``cases_read`` permission.

        :param filter_finding_type: Returns only groups whose grouping definition covers this ``@finding_type`` value. To match more than one
            finding type, repeat the parameter.
        :type filter_finding_type: [RemediationGroupFindingType], optional
        :param filter_query: Returns only groups with at least one open finding that matches the query. Use the security findings
            search syntax with attributes from the
            `security findings schema <https://docs.datadoghq.com/security/guide/findings-schema/>`_ , prefixed by ``@``.
            For example, ``@severity:(critical OR high)`` returns groups with at least one critical or high finding.
            The group's counts still include every finding in the group. The query can be at most 2048 bytes after
            JSON encoding, and the parameter can appear only once.
        :type filter_query: str, optional
        :param filter_status: Returns only groups with this status. To match more than one status, repeat the parameter. Without it,
            groups of every status are returned. A closed group with neither open nor auto-closed findings is
            returned with zero counts, unless the request has ``filter[query]``.
        :type filter_status: [RemediationGroupStatus], optional
        :param filter_assignee_id: Returns only groups whose case is assigned to this user, given as a user UUID. ``unassigned`` returns the
            groups whose case has no assignee and the groups with no case. To match more than one assignee, repeat
            the parameter, with at most 50 distinct values.
        :type filter_assignee_id: [str], optional
        :param sort: Comma-separated list of sort fields. Prefix a field with ``-`` to sort in descending order.
            ``findings.by_severity`` sorts by the critical count, then high, medium, low, info, none, and unknown.
            ``findings.total`` sorts by the total finding count. By default, groups are sorted by critical count,
            then high count, then total finding count, all in descending order. Closed groups with no open findings
            come after the other groups, the group whose case changed most recently first.
        :type sort: str, optional
        :param page_size: Number of groups in a page.
        :type page_size: int, optional
        :param page_number: Page to return, starting at 1.
        :type page_number: int, optional
        :param include: Adds each group's case to ``included``. ``case`` is the only supported value.
        :type include: RemediationGroupInclude, optional
        :rtype: SearchRemediationGroupsResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_finding_type is not unset:
            kwargs["filter_finding_type"] = filter_finding_type

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if filter_assignee_id is not unset:
            kwargs["filter_assignee_id"] = filter_assignee_id

        if sort is not unset:
            kwargs["sort"] = sort

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if include is not unset:
            kwargs["include"] = include

        return self._search_remediation_groups_endpoint.call_with_http_info(**kwargs)

    def search_remediation_groups_with_pagination(
        self,
        *,
        filter_finding_type: Union[List[RemediationGroupFindingType], UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        filter_status: Union[List[RemediationGroupStatus], UnsetType] = unset,
        filter_assignee_id: Union[List[str], UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        include: Union[RemediationGroupInclude, UnsetType] = unset,
    ) -> collections.abc.Iterable[RemediationGroupData]:
        """Search remediation groups.

        Provide a paginated version of :meth:`search_remediation_groups`, returning all items.

        :param filter_finding_type: Returns only groups whose grouping definition covers this ``@finding_type`` value. To match more than one
            finding type, repeat the parameter.
        :type filter_finding_type: [RemediationGroupFindingType], optional
        :param filter_query: Returns only groups with at least one open finding that matches the query. Use the security findings
            search syntax with attributes from the
            `security findings schema <https://docs.datadoghq.com/security/guide/findings-schema/>`_ , prefixed by ``@``.
            For example, ``@severity:(critical OR high)`` returns groups with at least one critical or high finding.
            The group's counts still include every finding in the group. The query can be at most 2048 bytes after
            JSON encoding, and the parameter can appear only once.
        :type filter_query: str, optional
        :param filter_status: Returns only groups with this status. To match more than one status, repeat the parameter. Without it,
            groups of every status are returned. A closed group with neither open nor auto-closed findings is
            returned with zero counts, unless the request has ``filter[query]``.
        :type filter_status: [RemediationGroupStatus], optional
        :param filter_assignee_id: Returns only groups whose case is assigned to this user, given as a user UUID. ``unassigned`` returns the
            groups whose case has no assignee and the groups with no case. To match more than one assignee, repeat
            the parameter, with at most 50 distinct values.
        :type filter_assignee_id: [str], optional
        :param sort: Comma-separated list of sort fields. Prefix a field with ``-`` to sort in descending order.
            ``findings.by_severity`` sorts by the critical count, then high, medium, low, info, none, and unknown.
            ``findings.total`` sorts by the total finding count. By default, groups are sorted by critical count,
            then high count, then total finding count, all in descending order. Closed groups with no open findings
            come after the other groups, the group whose case changed most recently first.
        :type sort: str, optional
        :param page_size: Number of groups in a page.
        :type page_size: int, optional
        :param page_number: Page to return, starting at 1.
        :type page_number: int, optional
        :param include: Adds each group's case to ``included``. ``case`` is the only supported value.
        :type include: RemediationGroupInclude, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[RemediationGroupData]
        """
        kwargs: Dict[str, Any] = {}
        if filter_finding_type is not unset:
            kwargs["filter_finding_type"] = filter_finding_type

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if filter_assignee_id is not unset:
            kwargs["filter_assignee_id"] = filter_assignee_id

        if sort is not unset:
            kwargs["sort"] = sort

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if include is not unset:
            kwargs["include"] = include

        local_page_size = get_attribute_from_path(kwargs, "page_size", 50)
        endpoint = self._search_remediation_groups_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "page_param": "page_number",
            "page_start": 1,
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def search_security_monitoring_histsignals(
        self,
        *,
        body: Union[SecurityMonitoringSignalListRequest, UnsetType] = unset,
    ) -> SecurityMonitoringSignalsListResponse:
        """Search hist signals.

        Search hist signals.

        :type body: SecurityMonitoringSignalListRequest, optional
        :rtype: SecurityMonitoringSignalsListResponse
        """
        kwargs: Dict[str, Any] = {}
        if body is not unset:
            kwargs["body"] = body

        return self._search_security_monitoring_histsignals_endpoint.call_with_http_info(**kwargs)

    def search_security_monitoring_signals(
        self,
        *,
        body: Union[SecurityMonitoringSignalListRequest, UnsetType] = unset,
    ) -> SecurityMonitoringSignalsListResponse:
        """Get a list of security signals.

        Returns security signals that match a search query.
        Both this endpoint and the GET endpoint can be used interchangeably for listing
        security signals.

        :type body: SecurityMonitoringSignalListRequest, optional
        :rtype: SecurityMonitoringSignalsListResponse
        """
        kwargs: Dict[str, Any] = {}
        if body is not unset:
            kwargs["body"] = body

        return self._search_security_monitoring_signals_endpoint.call_with_http_info(**kwargs)

    def search_security_monitoring_signals_with_pagination(
        self,
        *,
        body: Union[SecurityMonitoringSignalListRequest, UnsetType] = unset,
    ) -> collections.abc.Iterable[SecurityMonitoringSignal]:
        """Get a list of security signals.

        Provide a paginated version of :meth:`search_security_monitoring_signals`, returning all items.

        :type body: SecurityMonitoringSignalListRequest, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[SecurityMonitoringSignal]
        """
        kwargs: Dict[str, Any] = {}
        if body is not unset:
            kwargs["body"] = body

        local_page_size = get_attribute_from_path(kwargs, "body.page.limit", 10)
        endpoint = self._search_security_monitoring_signals_endpoint
        set_attribute_from_path(kwargs, "body.page.limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "body.page.cursor",
            "cursor_path": "meta.page.after",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def send_security_monitoring_notification_preview(
        self,
        body: CreateNotificationRuleParameters,
    ) -> NotificationRulePreviewResponse:
        """Test a notification rule.

        Send a notification preview to test that a notification rule's targets are properly configured.
        The request body has the same shape as the body of ``CreateSignalNotificationRule`` and ``CreateVulnerabilityNotificationRule``.
        The preview sends test notifications to the targets but doesn't save a notification rule. To save the rule, use
        ``CreateSignalNotificationRule`` or ``CreateVulnerabilityNotificationRule``.

        Fields to set in ``data.attributes`` :

        * ``selectors.trigger_source`` : ``security_signals`` for a signal-based rule, or ``security_findings`` for a rule on security findings and vulnerabilities.
        * ``selectors.rule_types`` : with ``security_signals`` , any of ``application_security`` , ``log_detection`` , ``workload_security``
          and ``signal_correlation``. With ``security_findings`` , any of
          ``application_code_vulnerability`` , ``application_library_vulnerability`` , ``attack_path`` , ``container_image_vulnerability`` ,
          ``identity_risk`` , ``misconfiguration`` , ``api_security`` , ``host_vulnerability`` , ``iac_misconfiguration`` , ``sast_vulnerability`` ,
          ``secret_vulnerability`` , ``workload_activity`` , ``sensitive_data`` and ``serverless_function_code_vulnerability``.
          Set at least one rule type. An empty list, or a rule type that doesn't match ``selectors.trigger_source`` , is rejected with HTTP 400.
          The preview runs once for each rule type in this list.
        * ``selectors.severities`` : any of ``critical`` , ``high`` , ``medium`` , ``low`` and ``info``. The value ``unknown`` is rejected with HTTP 400.
        * `selectors.query`: one or several `key:value ``pairs on tags and attributes, for example`` env:prod`, up to 6,000 characters.
        * ``targets`` : a list of 1 to 20 notification handles, each starting with ``@`` and up to 500 characters. Use ``@<EMAIL>`` for an email address,
          ``@slack-<CHANNEL>`` or ``@slack-<ACCOUNT>-<CHANNEL>`` for a Slack channel, ``@pagerduty-<SERVICE_NAME>`` for a PagerDuty service,
          and ``@webhook-<WEBHOOK_NAME>`` for a webhook. Other integrations use ``@<INTEGRATION_NAME>-<VALUES>`` , such as ``@teams-`` or ``@jira-``.
          Handles that contain parentheses ``()`` are not supported. In HIPAA-compliant organizations, webhook targets are rejected with a 403.
          With ``security_findings`` , ``@case-`` , ``@incident-`` , ``@jira-`` and ``@linear-`` targets are rejected with HTTP 400.
        * ``time_aggregation`` : with ``security_signals`` , leave it out or set it to ``0``. With ``security_findings`` , leave it out, set it to ``0`` ,
          or set it between 1,800 and 2,592,000 seconds (30 minutes to 30 days). ``@workflow-`` targets are rejected when it's greater than ``0``.

        The integration behind each target (Slack, PagerDuty, and so on) must already be configured in Datadog.
        The response has one result per rule type. ``SUCCESS`` means a matching event was found and the test notification was queued.
        ``DEFAULT`` means no matching event was found and a placeholder test notification was queued instead.
        ``ERROR`` means the test notification couldn't be built or queued. A queued notification can still fail to reach its target later,
        for example when the target's integration isn't configured or a target team doesn't exist, and the response doesn't report it.

        :type body: CreateNotificationRuleParameters
        :rtype: NotificationRulePreviewResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._send_security_monitoring_notification_preview_endpoint.call_with_http_info(**kwargs)

    def start_security_monitoring_batch_migration(
        self,
        batch_id: UUID,
    ) -> None:
        """Start a batch migration.

        Start translating the ``pending`` resources of a ``draft`` batch migration into Cloud SIEM
        detection rules. The batch migration moves to ``in_progress`` , and its resources are
        translated asynchronously. Once no resource is ``pending`` or ``in_progress`` , the batch
        migration moves to ``completed``. Starting an ``in_progress`` batch migration again does not
        queue duplicate work, so the request can be safely retried, including after a timeout or
        a ``5xx`` error. Returns ``409 Conflict`` if the batch migration is ``completed`` or ``canceled``.

        An organization can translate up to 2000 resources in total across all of its batch
        migrations. Resources that were already processed count toward this limit even after
        they are deleted, and ``pending`` resources of ``in_progress`` batch migrations reserve
        capacity. Returns ``409 Conflict`` if starting the batch migration would exceed this limit.
        To request a higher limit for your organization, contact
        `Datadog support <https://docs.datadoghq.com/help/>`_.

        :param batch_id: The UUID of the batch migration.
        :type batch_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["batch_id"] = batch_id

        return self._start_security_monitoring_batch_migration_endpoint.call_with_http_info(**kwargs)

    def start_security_monitoring_rule_proposal(
        self,
        body: SecurityMonitoringRuleProposalStartRequest,
    ) -> SecurityMonitoringRuleProposalStartResponse:
        """Start a rule proposal.

        Start generating a proposed Cloud SIEM detection rule from a natural-language
        description, or from an SPL or KQL rule. The proposal is based on your organization's
        log sources, log fields, and existing detection rules. When logs from the matching
        source are available, the proposed query is tested against your recent logs.

        The proposed rule is generated asynchronously. This endpoint returns a proposal ``id``
        with the status ``pending``. To get the proposed rule, pass this ``id`` to the get-a-rule-proposal
        endpoint and poll the endpoint until the status is ``completed`` or ``failed``. A proposal
        usually takes a few minutes, and up to 10 minutes.

        This endpoint does not create or modify any detection rules in Cloud SIEM. To translate
        many rules at once, use batch migrations instead.

        :type body: SecurityMonitoringRuleProposalStartRequest
        :rtype: SecurityMonitoringRuleProposalStartResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._start_security_monitoring_rule_proposal_endpoint.call_with_http_info(**kwargs)

    def test_existing_security_monitoring_rule(
        self,
        rule_id: str,
        body: SecurityMonitoringRuleTestRequest,
    ) -> SecurityMonitoringRuleTestResponse:
        """Test an existing rule.

        Test an existing rule.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :type body: SecurityMonitoringRuleTestRequest
        :rtype: SecurityMonitoringRuleTestResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._test_existing_security_monitoring_rule_endpoint.call_with_http_info(**kwargs)

    def test_security_monitoring_rule(
        self,
        body: SecurityMonitoringRuleTestRequest,
    ) -> SecurityMonitoringRuleTestResponse:
        """Test a rule.

        Test a rule.

        :type body: SecurityMonitoringRuleTestRequest
        :rtype: SecurityMonitoringRuleTestResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._test_security_monitoring_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_filter(
        self,
        security_filter_id: str,
        body: SecurityFilterUpdateRequest,
    ) -> SecurityFilterResponse:
        """Update a security filter.

        Update a specific security filter.
        Returns the security filter object when the request is successful.

        :param security_filter_id: The ID of the security filter.
        :type security_filter_id: str
        :param body: New definition of the security filter.
        :type body: SecurityFilterUpdateRequest
        :rtype: SecurityFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["security_filter_id"] = security_filter_id

        kwargs["body"] = body

        return self._update_security_filter_endpoint.call_with_http_info(**kwargs)

    def update_security_monitoring_batch_migration(
        self,
        batch_id: UUID,
        body: SecurityMonitoringBatchMigrationUpdateRequest,
    ) -> SecurityMonitoringBatchMigrationResponse:
        """Update a batch migration.

        Update the name, description, or tags of a batch migration, in any status. At least
        one of these attributes must be provided. Omitted attributes are left unchanged, and
        ``tags`` replaces the full list of tags.

        :param batch_id: The UUID of the batch migration.
        :type batch_id: UUID
        :type body: SecurityMonitoringBatchMigrationUpdateRequest
        :rtype: SecurityMonitoringBatchMigrationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["batch_id"] = batch_id

        kwargs["body"] = body

        return self._update_security_monitoring_batch_migration_endpoint.call_with_http_info(**kwargs)

    def update_security_monitoring_batch_migration_resource(
        self,
        batch_id: UUID,
        resource_id: UUID,
        body: SecurityMonitoringBatchMigrationResourceUpdateRequest,
    ) -> SecurityMonitoringBatchMigrationResourceResponse:
        """Update a batch migration resource.

        Update a resource of a batch migration. At least one of ``name`` , ``description`` ,
        ``inputType`` , or ``input`` must be provided. ``name`` and ``description`` can be updated at
        any time. ``inputType`` and ``input`` can only be updated while the resource is ``pending`` ;
        otherwise, the request returns ``409 Conflict``. The translated ``output`` cannot be edited.

        :param batch_id: The UUID of the batch migration.
        :type batch_id: UUID
        :param resource_id: The UUID of the batch migration resource.
        :type resource_id: UUID
        :type body: SecurityMonitoringBatchMigrationResourceUpdateRequest
        :rtype: SecurityMonitoringBatchMigrationResourceResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["batch_id"] = batch_id

        kwargs["resource_id"] = resource_id

        kwargs["body"] = body

        return self._update_security_monitoring_batch_migration_resource_endpoint.call_with_http_info(**kwargs)

    def update_security_monitoring_critical_asset(
        self,
        critical_asset_id: str,
        body: SecurityMonitoringCriticalAssetUpdateRequest,
    ) -> SecurityMonitoringCriticalAssetResponse:
        """Update a critical asset.

        Update a specific dynamic severity rule (previously called critical assets).

        :param critical_asset_id: The ID of the critical asset.
        :type critical_asset_id: str
        :param body: New definition of the critical asset. Supports partial updates.
        :type body: SecurityMonitoringCriticalAssetUpdateRequest
        :rtype: SecurityMonitoringCriticalAssetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["critical_asset_id"] = critical_asset_id

        kwargs["body"] = body

        return self._update_security_monitoring_critical_asset_endpoint.call_with_http_info(**kwargs)

    def update_security_monitoring_dataset(
        self,
        dataset_id: str,
        body: SecurityMonitoringDatasetUpdateRequest,
    ) -> None:
        """Update a dataset.

        Update an existing Cloud SIEM dataset. The current version of the dataset can be
        provided to detect concurrent modifications.

        :param dataset_id: The UUID of the dataset.
        :type dataset_id: str
        :type body: SecurityMonitoringDatasetUpdateRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["dataset_id"] = dataset_id

        kwargs["body"] = body

        return self._update_security_monitoring_dataset_endpoint.call_with_http_info(**kwargs)

    def update_security_monitoring_integration_config(
        self,
        integration_config_id: str,
        body: SecurityMonitoringIntegrationConfigUpdateRequest,
    ) -> SecurityMonitoringIntegrationConfigResponse:
        """Update an entity context sync configuration.

        Update an existing entity context sync configuration. Supports partial updates; only the fields provided in the request body are modified.

        :param integration_config_id: The ID of the entity context sync configuration.
        :type integration_config_id: str
        :param body: The fields to update on the integration configuration.
        :type body: SecurityMonitoringIntegrationConfigUpdateRequest
        :rtype: SecurityMonitoringIntegrationConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["integration_config_id"] = integration_config_id

        kwargs["body"] = body

        return self._update_security_monitoring_integration_config_endpoint.call_with_http_info(**kwargs)

    def update_security_monitoring_rule(
        self,
        rule_id: str,
        body: SecurityMonitoringRuleUpdatePayload,
    ) -> SecurityMonitoringRuleResponse:
        """Update an existing rule.

        Update an existing rule. When updating ``cases`` , ``queries`` or ``options`` , the whole field
        must be included. For example, when modifying a query all queries must be included.
        Default rules can only be updated to be enabled, to change notifications, or to update
        the tags (default tags cannot be removed).

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :type body: SecurityMonitoringRuleUpdatePayload
        :rtype: SecurityMonitoringRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_monitoring_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_monitoring_suppression(
        self,
        suppression_id: str,
        body: SecurityMonitoringSuppressionUpdateRequest,
    ) -> SecurityMonitoringSuppressionResponse:
        """Update a suppression rule.

        Update a specific suppression rule.

        :param suppression_id: The ID of the suppression rule
        :type suppression_id: str
        :param body: New definition of the suppression rule. Supports partial updates.
        :type body: SecurityMonitoringSuppressionUpdateRequest
        :rtype: SecurityMonitoringSuppressionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["suppression_id"] = suppression_id

        kwargs["body"] = body

        return self._update_security_monitoring_suppression_endpoint.call_with_http_info(**kwargs)

    def validate_security_monitoring_integration_config(
        self,
        integration_config_id: str,
    ) -> None:
        """Validate an entity context sync configuration.

        Validate the credentials currently stored on an existing entity context sync configuration.
        Returns a 200 status code if the credentials are still valid against the external entity source.

        :param integration_config_id: The ID of the entity context sync configuration.
        :type integration_config_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["integration_config_id"] = integration_config_id

        return self._validate_security_monitoring_integration_config_endpoint.call_with_http_info(**kwargs)

    def validate_security_monitoring_integration_credentials(
        self,
        body: SecurityMonitoringIntegrationCredentialsValidateRequest,
    ) -> None:
        """Validate entity context sync credentials.

        Validate a set of credentials against the external entity source before creating a sync configuration.
        Returns a 200 status code if the credentials are valid.

        :param body: The credentials to validate.
        :type body: SecurityMonitoringIntegrationCredentialsValidateRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._validate_security_monitoring_integration_credentials_endpoint.call_with_http_info(**kwargs)

    def validate_security_monitoring_rule(
        self,
        body: Union[
            SecurityMonitoringRuleValidatePayload,
            SecurityMonitoringStandardRulePayload,
            SecurityMonitoringSignalRulePayload,
            CloudConfigurationRulePayload,
        ],
    ) -> None:
        """Validate a detection rule.

        Validate a detection rule.

        :type body: SecurityMonitoringRuleValidatePayload
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._validate_security_monitoring_rule_endpoint.call_with_http_info(**kwargs)

    def validate_security_monitoring_suppression(
        self,
        body: SecurityMonitoringSuppressionCreateRequest,
    ) -> None:
        """Validate a suppression rule.

        Validate a suppression rule.

        :type body: SecurityMonitoringSuppressionCreateRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._validate_security_monitoring_suppression_endpoint.call_with_http_info(**kwargs)
