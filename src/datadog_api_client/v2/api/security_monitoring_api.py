# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

import collections
from typing import Any, Dict, List, Union
import warnings

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.model_utils import (
    datetime,
    set_attribute_from_path,
    get_attribute_from_path,
    file_type,
    UnsetType,
    unset,
    UUID,
)
from datadog_api_client.v2.model.create_custom_framework_response import CreateCustomFrameworkResponse
from datadog_api_client.v2.model.create_custom_framework_request import CreateCustomFrameworkRequest
from datadog_api_client.v2.model.delete_custom_framework_response import DeleteCustomFrameworkResponse
from datadog_api_client.v2.model.get_custom_framework_response import GetCustomFrameworkResponse
from datadog_api_client.v2.model.update_custom_framework_response import UpdateCustomFrameworkResponse
from datadog_api_client.v2.model.update_custom_framework_request import UpdateCustomFrameworkRequest
from datadog_api_client.v2.model.get_resource_evaluation_filters_response import GetResourceEvaluationFiltersResponse
from datadog_api_client.v2.model.update_resource_evaluation_filters_response import (
    UpdateResourceEvaluationFiltersResponse,
)
from datadog_api_client.v2.model.update_resource_evaluation_filters_request import (
    UpdateResourceEvaluationFiltersRequest,
)
from datadog_api_client.v2.model.list_findings_response import ListFindingsResponse
from datadog_api_client.v2.model.finding_evaluation import FindingEvaluation
from datadog_api_client.v2.model.finding_status import FindingStatus
from datadog_api_client.v2.model.finding_vulnerability_type import FindingVulnerabilityType
from datadog_api_client.v2.model.finding import Finding
from datadog_api_client.v2.model.get_finding_response import GetFindingResponse
from datadog_api_client.v2.model.list_security_findings_response import ListSecurityFindingsResponse
from datadog_api_client.v2.model.security_findings_sort import SecurityFindingsSort
from datadog_api_client.v2.model.security_findings_data import SecurityFindingsData
from datadog_api_client.v2.model.assignee_response import AssigneeResponse
from datadog_api_client.v2.model.assignee_request import AssigneeRequest
from datadog_api_client.v2.model.default_inbox_rules_response import DefaultInboxRulesResponse
from datadog_api_client.v2.model.default_inbox_rule_response import DefaultInboxRuleResponse
from datadog_api_client.v2.model.due_date_rules_response import DueDateRulesResponse
from datadog_api_client.v2.model.due_date_rule_response import DueDateRuleResponse
from datadog_api_client.v2.model.due_date_rule_create_request import DueDateRuleCreateRequest
from datadog_api_client.v2.model.due_date_rule_reorder_response import DueDateRuleReorderResponse
from datadog_api_client.v2.model.due_date_rule_reorder_request import DueDateRuleReorderRequest
from datadog_api_client.v2.model.due_date_rule_update_request import DueDateRuleUpdateRequest
from datadog_api_client.v2.model.inbox_rules_response import InboxRulesResponse
from datadog_api_client.v2.model.inbox_rule_response import InboxRuleResponse
from datadog_api_client.v2.model.inbox_rule_create_request import InboxRuleCreateRequest
from datadog_api_client.v2.model.inbox_rule_reorder_response import InboxRuleReorderResponse
from datadog_api_client.v2.model.inbox_rule_reorder_request import InboxRuleReorderRequest
from datadog_api_client.v2.model.inbox_rule_update_request import InboxRuleUpdateRequest
from datadog_api_client.v2.model.mute_rules_response import MuteRulesResponse
from datadog_api_client.v2.model.mute_rule_response import MuteRuleResponse
from datadog_api_client.v2.model.mute_rule_create_request import MuteRuleCreateRequest
from datadog_api_client.v2.model.mute_rule_reorder_response import MuteRuleReorderResponse
from datadog_api_client.v2.model.mute_rule_reorder_request import MuteRuleReorderRequest
from datadog_api_client.v2.model.mute_rule_update_request import MuteRuleUpdateRequest
from datadog_api_client.v2.model.severity_modifier_rules_response import SeverityModifierRulesResponse
from datadog_api_client.v2.model.severity_modifier_rule_response import SeverityModifierRuleResponse
from datadog_api_client.v2.model.severity_modifier_rule_create_request import SeverityModifierRuleCreateRequest
from datadog_api_client.v2.model.severity_modifier_rule_reorder_response import SeverityModifierRuleReorderResponse
from datadog_api_client.v2.model.severity_modifier_rule_reorder_request import SeverityModifierRuleReorderRequest
from datadog_api_client.v2.model.severity_modifier_rule_update_request import SeverityModifierRuleUpdateRequest
from datadog_api_client.v2.model.ticket_creation_rules_response import TicketCreationRulesResponse
from datadog_api_client.v2.model.ticket_creation_rule_response import TicketCreationRuleResponse
from datadog_api_client.v2.model.ticket_creation_rule_create_request import TicketCreationRuleCreateRequest
from datadog_api_client.v2.model.ticket_creation_rule_reorder_response import TicketCreationRuleReorderResponse
from datadog_api_client.v2.model.ticket_creation_rule_reorder_request import TicketCreationRuleReorderRequest
from datadog_api_client.v2.model.ticket_creation_rule_update_request import TicketCreationRuleUpdateRequest
from datadog_api_client.v2.model.detach_case_request import DetachCaseRequest
from datadog_api_client.v2.model.finding_case_response_array import FindingCaseResponseArray
from datadog_api_client.v2.model.create_case_request_array import CreateCaseRequestArray
from datadog_api_client.v2.model.finding_case_response import FindingCaseResponse
from datadog_api_client.v2.model.attach_case_request import AttachCaseRequest
from datadog_api_client.v2.model.attach_jira_issue_request import AttachJiraIssueRequest
from datadog_api_client.v2.model.create_jira_issue_request_array import CreateJiraIssueRequestArray
from datadog_api_client.v2.model.attach_linear_issue_request import AttachLinearIssueRequest
from datadog_api_client.v2.model.create_linear_issue_request_array import CreateLinearIssueRequestArray
from datadog_api_client.v2.model.mute_findings_response import MuteFindingsResponse
from datadog_api_client.v2.model.mute_findings_request import MuteFindingsRequest
from datadog_api_client.v2.model.finding_notification_rule_list_response import FindingNotificationRuleListResponse
from datadog_api_client.v2.model.finding_notification_rule_response import FindingNotificationRuleResponse
from datadog_api_client.v2.model.create_finding_notification_rule_request import CreateFindingNotificationRuleRequest
from datadog_api_client.v2.model.finding_notification_preview_response import FindingNotificationPreviewResponse
from datadog_api_client.v2.model.preview_finding_notification_rule_request import PreviewFindingNotificationRuleRequest
from datadog_api_client.v2.model.update_finding_notification_rule_request import UpdateFindingNotificationRuleRequest
from datadog_api_client.v2.model.security_findings_search_request import SecurityFindingsSearchRequest
from datadog_api_client.v2.model.attach_service_now_ticket_request import AttachServiceNowTicketRequest
from datadog_api_client.v2.model.create_service_now_ticket_request_array import CreateServiceNowTicketRequestArray
from datadog_api_client.v2.model.severity_override_response import SeverityOverrideResponse
from datadog_api_client.v2.model.severity_override_request import SeverityOverrideRequest
from datadog_api_client.v2.model.search_remediation_groups_response import SearchRemediationGroupsResponse
from datadog_api_client.v2.model.remediation_group_finding_type import RemediationGroupFindingType
from datadog_api_client.v2.model.remediation_group_status import RemediationGroupStatus
from datadog_api_client.v2.model.remediation_group_include import RemediationGroupInclude
from datadog_api_client.v2.model.remediation_group_data import RemediationGroupData
from datadog_api_client.v2.model.get_remediation_group_response import GetRemediationGroupResponse
from datadog_api_client.v2.model.list_assets_sbo_ms_response import ListAssetsSBOMsResponse
from datadog_api_client.v2.model.asset_type import AssetType
from datadog_api_client.v2.model.sbom_component_license_type import SBOMComponentLicenseType
from datadog_api_client.v2.model.get_sbom_response import GetSBOMResponse
from datadog_api_client.v2.model.sbom_format import SBOMFormat
from datadog_api_client.v2.model.scanned_assets_metadata import ScannedAssetsMetadata
from datadog_api_client.v2.model.cloud_asset_type import CloudAssetType
from datadog_api_client.v2.model.io_c_explorer_list_response import IoCExplorerListResponse
from datadog_api_client.v2.model.io_c_triage_state import IoCTriageState
from datadog_api_client.v2.model.get_io_c_indicator_response import GetIoCIndicatorResponse
from datadog_api_client.v2.model.io_c_triage_write_response import IoCTriageWriteResponse
from datadog_api_client.v2.model.io_c_triage_write_request import IoCTriageWriteRequest
from datadog_api_client.v2.model.muted_indicators_list_response import MutedIndicatorsListResponse
from datadog_api_client.v2.model.muted_indicator_sort_field import MutedIndicatorSortField
from datadog_api_client.v2.model.muted_indicator_sort_order import MutedIndicatorSortOrder
from datadog_api_client.v2.model.notification_rules_list_response import NotificationRulesListResponse
from datadog_api_client.v2.model.notification_rule_response import NotificationRuleResponse
from datadog_api_client.v2.model.create_notification_rule_parameters import CreateNotificationRuleParameters
from datadog_api_client.v2.model.patch_notification_rule_parameters import PatchNotificationRuleParameters
from datadog_api_client.v2.model.list_vulnerabilities_response import ListVulnerabilitiesResponse
from datadog_api_client.v2.model.vulnerability_type import VulnerabilityType
from datadog_api_client.v2.model.vulnerability_severity import VulnerabilitySeverity
from datadog_api_client.v2.model.vulnerability_status import VulnerabilityStatus
from datadog_api_client.v2.model.vulnerability_tool import VulnerabilityTool
from datadog_api_client.v2.model.vulnerability_ecosystem import VulnerabilityEcosystem
from datadog_api_client.v2.model.cyclone_dx_bom import CycloneDXBom
from datadog_api_client.v2.model.list_vulnerable_assets_response import ListVulnerableAssetsResponse
from datadog_api_client.v2.model.security_monitoring_batch_migrations_list_response import (
    SecurityMonitoringBatchMigrationsListResponse,
)
from datadog_api_client.v2.model.security_monitoring_batch_migration_response import (
    SecurityMonitoringBatchMigrationResponse,
)
from datadog_api_client.v2.model.security_monitoring_batch_migration_create_request import (
    SecurityMonitoringBatchMigrationCreateRequest,
)
from datadog_api_client.v2.model.security_monitoring_batch_migration_update_request import (
    SecurityMonitoringBatchMigrationUpdateRequest,
)
from datadog_api_client.v2.model.security_monitoring_batch_migration_publish_response import (
    SecurityMonitoringBatchMigrationPublishResponse,
)
from datadog_api_client.v2.model.security_monitoring_batch_migration_publish_request import (
    SecurityMonitoringBatchMigrationPublishRequest,
)
from datadog_api_client.v2.model.security_monitoring_batch_migration_resources_delete_request import (
    SecurityMonitoringBatchMigrationResourcesDeleteRequest,
)
from datadog_api_client.v2.model.security_monitoring_batch_migration_resources_list_response import (
    SecurityMonitoringBatchMigrationResourcesListResponse,
)
from datadog_api_client.v2.model.security_monitoring_batch_migration_resources_create_response import (
    SecurityMonitoringBatchMigrationResourcesCreateResponse,
)
from datadog_api_client.v2.model.security_monitoring_batch_migration_resources_create_request import (
    SecurityMonitoringBatchMigrationResourcesCreateRequest,
)
from datadog_api_client.v2.model.security_monitoring_batch_migration_resource_response import (
    SecurityMonitoringBatchMigrationResourceResponse,
)
from datadog_api_client.v2.model.security_monitoring_batch_migration_resource_update_request import (
    SecurityMonitoringBatchMigrationResourceUpdateRequest,
)
from datadog_api_client.v2.model.security_monitoring_critical_assets_response import (
    SecurityMonitoringCriticalAssetsResponse,
)
from datadog_api_client.v2.model.security_monitoring_critical_asset_response import (
    SecurityMonitoringCriticalAssetResponse,
)
from datadog_api_client.v2.model.security_monitoring_critical_asset_create_request import (
    SecurityMonitoringCriticalAssetCreateRequest,
)
from datadog_api_client.v2.model.security_monitoring_critical_asset_update_request import (
    SecurityMonitoringCriticalAssetUpdateRequest,
)
from datadog_api_client.v2.model.security_monitoring_integration_configs_response import (
    SecurityMonitoringIntegrationConfigsResponse,
)
from datadog_api_client.v2.model.security_monitoring_integration_type import SecurityMonitoringIntegrationType
from datadog_api_client.v2.model.security_monitoring_integration_config_response import (
    SecurityMonitoringIntegrationConfigResponse,
)
from datadog_api_client.v2.model.security_monitoring_integration_config_create_request import (
    SecurityMonitoringIntegrationConfigCreateRequest,
)
from datadog_api_client.v2.model.security_monitoring_aws_identity_center_aws_accounts_response import (
    SecurityMonitoringAWSIdentityCenterAWSAccountsResponse,
)
from datadog_api_client.v2.model.security_monitoring_entra_id_azure_app_registrations_response import (
    SecurityMonitoringEntraIdAzureAppRegistrationsResponse,
)
from datadog_api_client.v2.model.security_monitoring_integration_credentials_validate_request import (
    SecurityMonitoringIntegrationCredentialsValidateRequest,
)
from datadog_api_client.v2.model.security_monitoring_integration_config_update_request import (
    SecurityMonitoringIntegrationConfigUpdateRequest,
)
from datadog_api_client.v2.model.security_monitoring_integration_activate_request import (
    SecurityMonitoringIntegrationActivateRequest,
)
from datadog_api_client.v2.model.notification_rule_preview_response import NotificationRulePreviewResponse
from datadog_api_client.v2.model.security_filters_response import SecurityFiltersResponse
from datadog_api_client.v2.model.security_filter_response import SecurityFilterResponse
from datadog_api_client.v2.model.security_filter_create_request import SecurityFilterCreateRequest
from datadog_api_client.v2.model.security_filter_versions_response import SecurityFilterVersionsResponse
from datadog_api_client.v2.model.security_filter_update_request import SecurityFilterUpdateRequest
from datadog_api_client.v2.model.security_monitoring_paginated_suppressions_response import (
    SecurityMonitoringPaginatedSuppressionsResponse,
)
from datadog_api_client.v2.model.security_monitoring_suppression_sort import SecurityMonitoringSuppressionSort
from datadog_api_client.v2.model.security_monitoring_suppression_response import SecurityMonitoringSuppressionResponse
from datadog_api_client.v2.model.security_monitoring_suppression_create_request import (
    SecurityMonitoringSuppressionCreateRequest,
)
from datadog_api_client.v2.model.security_monitoring_suppressions_response import SecurityMonitoringSuppressionsResponse
from datadog_api_client.v2.model.security_monitoring_rule_create_payload import SecurityMonitoringRuleCreatePayload
from datadog_api_client.v2.model.security_monitoring_standard_rule_create_payload import (
    SecurityMonitoringStandardRuleCreatePayload,
)
from datadog_api_client.v2.model.security_monitoring_signal_rule_create_payload import (
    SecurityMonitoringSignalRuleCreatePayload,
)
from datadog_api_client.v2.model.cloud_configuration_rule_create_payload import CloudConfigurationRuleCreatePayload
from datadog_api_client.v2.model.security_monitoring_suppression_update_request import (
    SecurityMonitoringSuppressionUpdateRequest,
)
from datadog_api_client.v2.model.get_suppression_version_history_response import GetSuppressionVersionHistoryResponse
from datadog_api_client.v2.model.security_monitoring_content_pack_states_response import (
    SecurityMonitoringContentPackStatesResponse,
)
from datadog_api_client.v2.model.security_monitoring_datasets_list_response import (
    SecurityMonitoringDatasetsListResponse,
)
from datadog_api_client.v2.model.security_monitoring_dataset_create_response import (
    SecurityMonitoringDatasetCreateResponse,
)
from datadog_api_client.v2.model.security_monitoring_dataset_create_request import (
    SecurityMonitoringDatasetCreateRequest,
)
from datadog_api_client.v2.model.security_monitoring_dataset_dependencies_response import (
    SecurityMonitoringDatasetDependenciesResponse,
)
from datadog_api_client.v2.model.security_monitoring_dataset_dependencies_request import (
    SecurityMonitoringDatasetDependenciesRequest,
)
from datadog_api_client.v2.model.security_monitoring_dataset_response import SecurityMonitoringDatasetResponse
from datadog_api_client.v2.model.security_monitoring_dataset_update_request import (
    SecurityMonitoringDatasetUpdateRequest,
)
from datadog_api_client.v2.model.security_monitoring_dataset_version_history_response import (
    SecurityMonitoringDatasetVersionHistoryResponse,
)
from datadog_api_client.v2.model.entity_context_response import EntityContextResponse
from datadog_api_client.v2.model.entity_context_entity_type import EntityContextEntityType
from datadog_api_client.v2.model.recently_updated_entities_response import RecentlyUpdatedEntitiesResponse
from datadog_api_client.v2.model.entity_context_revisions_mode import EntityContextRevisionsMode
from datadog_api_client.v2.model.single_entity_context_response import SingleEntityContextResponse
from datadog_api_client.v2.model.matching_signals_response import MatchingSignalsResponse
from datadog_api_client.v2.model.security_monitoring_list_rules_response import SecurityMonitoringListRulesResponse
from datadog_api_client.v2.model.security_monitoring_rule_sort import SecurityMonitoringRuleSort
from datadog_api_client.v2.model.security_monitoring_rule_response import SecurityMonitoringRuleResponse
from datadog_api_client.v2.model.security_monitoring_rule_bulk_delete_response import (
    SecurityMonitoringRuleBulkDeleteResponse,
)
from datadog_api_client.v2.model.security_monitoring_rule_bulk_delete_payload import (
    SecurityMonitoringRuleBulkDeletePayload,
)
from datadog_api_client.v2.model.security_monitoring_rule_bulk_export_payload import (
    SecurityMonitoringRuleBulkExportPayload,
)
from datadog_api_client.v2.model.security_monitoring_rule_convert_response import SecurityMonitoringRuleConvertResponse
from datadog_api_client.v2.model.security_monitoring_rule_convert_payload import SecurityMonitoringRuleConvertPayload
from datadog_api_client.v2.model.security_monitoring_standard_rule_payload import SecurityMonitoringStandardRulePayload
from datadog_api_client.v2.model.security_monitoring_signal_rule_payload import SecurityMonitoringSignalRulePayload
from datadog_api_client.v2.model.security_monitoring_rule_convert_bulk_payload import (
    SecurityMonitoringRuleConvertBulkPayload,
)
from datadog_api_client.v2.model.security_monitoring_rule_health_list_response import (
    SecurityMonitoringRuleHealthListResponse,
)
from datadog_api_client.v2.model.security_monitoring_rule_health_status import SecurityMonitoringRuleHealthStatus
from datadog_api_client.v2.model.security_monitoring_rule_health_batch_get_request import (
    SecurityMonitoringRuleHealthBatchGetRequest,
)
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_list_response import (
    SecurityMonitoringRuleHygieneActionListResponse,
)
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_request import (
    SecurityMonitoringRuleHygieneActionBatchRequest,
)
from datadog_api_client.v2.model.security_monitoring_rule_proposal_start_response import (
    SecurityMonitoringRuleProposalStartResponse,
)
from datadog_api_client.v2.model.security_monitoring_rule_proposal_start_request import (
    SecurityMonitoringRuleProposalStartRequest,
)
from datadog_api_client.v2.model.security_monitoring_rule_proposal_response import (
    SecurityMonitoringRuleProposalResponse,
)
from datadog_api_client.v2.model.security_monitoring_rule_test_response import SecurityMonitoringRuleTestResponse
from datadog_api_client.v2.model.security_monitoring_rule_test_request import SecurityMonitoringRuleTestRequest
from datadog_api_client.v2.model.security_monitoring_rule_validate_payload import SecurityMonitoringRuleValidatePayload
from datadog_api_client.v2.model.cloud_configuration_rule_payload import CloudConfigurationRulePayload
from datadog_api_client.v2.model.security_monitoring_rule_update_payload import SecurityMonitoringRuleUpdatePayload
from datadog_api_client.v2.model.security_monitoring_rule_health_response import SecurityMonitoringRuleHealthResponse
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_response import (
    SecurityMonitoringRuleHygieneActionResponse,
)
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_request import (
    SecurityMonitoringRuleHygieneActionRequest,
)
from datadog_api_client.v2.model.get_rule_version_history_response import GetRuleVersionHistoryResponse
from datadog_api_client.v2.model.sample_log_generation_subscriptions_response import (
    SampleLogGenerationSubscriptionsResponse,
)
from datadog_api_client.v2.model.sample_log_generation_subscriptions_status_filter import (
    SampleLogGenerationSubscriptionsStatusFilter,
)
from datadog_api_client.v2.model.sample_log_generation_subscription_response import (
    SampleLogGenerationSubscriptionResponse,
)
from datadog_api_client.v2.model.sample_log_generation_subscription_create_request import (
    SampleLogGenerationSubscriptionCreateRequest,
)
from datadog_api_client.v2.model.sample_log_generation_bulk_subscription_response import (
    SampleLogGenerationBulkSubscriptionResponse,
)
from datadog_api_client.v2.model.sample_log_generation_bulk_subscription_request import (
    SampleLogGenerationBulkSubscriptionRequest,
)
from datadog_api_client.v2.model.signal_grouping_strategy_list_response import SignalGroupingStrategyListResponse
from datadog_api_client.v2.model.signal_grouping_strategy_type import SignalGroupingStrategyType
from datadog_api_client.v2.model.signal_grouping_strategy_sort import SignalGroupingStrategySort
from datadog_api_client.v2.model.signal_grouping_strategy_response import SignalGroupingStrategyResponse
from datadog_api_client.v2.model.signal_grouping_strategy_create_request import SignalGroupingStrategyCreateRequest
from datadog_api_client.v2.model.signal_grouping_strategy_update_request import SignalGroupingStrategyUpdateRequest
from datadog_api_client.v2.model.signal_grouping_strategy_configuration_response import (
    SignalGroupingStrategyConfigurationResponse,
)
from datadog_api_client.v2.model.signal_grouping_strategy_configuration_update_request import (
    SignalGroupingStrategyConfigurationUpdateRequest,
)
from datadog_api_client.v2.model.security_monitoring_signals_list_response import SecurityMonitoringSignalsListResponse
from datadog_api_client.v2.model.security_monitoring_signals_sort import SecurityMonitoringSignalsSort
from datadog_api_client.v2.model.security_monitoring_signal import SecurityMonitoringSignal
from datadog_api_client.v2.model.security_monitoring_signals_bulk_triage_update_response import (
    SecurityMonitoringSignalsBulkTriageUpdateResponse,
)
from datadog_api_client.v2.model.security_monitoring_signals_bulk_assignee_update_request import (
    SecurityMonitoringSignalsBulkAssigneeUpdateRequest,
)
from datadog_api_client.v2.model.security_monitoring_signals_bulk_state_update_request import (
    SecurityMonitoringSignalsBulkStateUpdateRequest,
)
from datadog_api_client.v2.model.security_monitoring_signals_bulk_update_request import (
    SecurityMonitoringSignalsBulkUpdateRequest,
)
from datadog_api_client.v2.model.security_monitoring_signal_list_request import SecurityMonitoringSignalListRequest
from datadog_api_client.v2.model.security_monitoring_signal_response import SecurityMonitoringSignalResponse
from datadog_api_client.v2.model.security_monitoring_signal_triage_update_response import (
    SecurityMonitoringSignalTriageUpdateResponse,
)
from datadog_api_client.v2.model.security_monitoring_signal_assignee_update_request import (
    SecurityMonitoringSignalAssigneeUpdateRequest,
)
from datadog_api_client.v2.model.signal_entities_response import SignalEntitiesResponse
from datadog_api_client.v2.model.security_monitoring_signal_incidents_update_request import (
    SecurityMonitoringSignalIncidentsUpdateRequest,
)
from datadog_api_client.v2.model.security_monitoring_signal_suggested_actions_response import (
    SecurityMonitoringSignalSuggestedActionsResponse,
)
from datadog_api_client.v2.model.security_monitoring_signal_state_update_request import (
    SecurityMonitoringSignalStateUpdateRequest,
)
from datadog_api_client.v2.model.security_monitoring_signal_update_request import SecurityMonitoringSignalUpdateRequest
from datadog_api_client.v2.model.security_monitoring_terraform_resource_type import (
    SecurityMonitoringTerraformResourceType,
)
from datadog_api_client.v2.model.security_monitoring_terraform_bulk_export_request import (
    SecurityMonitoringTerraformBulkExportRequest,
)
from datadog_api_client.v2.model.security_monitoring_terraform_export_response import (
    SecurityMonitoringTerraformExportResponse,
)
from datadog_api_client.v2.model.security_monitoring_terraform_convert_request import (
    SecurityMonitoringTerraformConvertRequest,
)
from datadog_api_client.v2.model.list_historical_jobs_response import ListHistoricalJobsResponse
from datadog_api_client.v2.model.job_create_response import JobCreateResponse
from datadog_api_client.v2.model.run_historical_job_request import RunHistoricalJobRequest
from datadog_api_client.v2.model.convert_job_results_to_signals_request import ConvertJobResultsToSignalsRequest
from datadog_api_client.v2.model.historical_job_response import HistoricalJobResponse
from datadog_api_client.v2.model.sast_rulesets_response import SastRulesetsResponse
from datadog_api_client.v2.model.default_rulesets_per_language_response import DefaultRulesetsPerLanguageResponse
from datadog_api_client.v2.model.get_multiple_rulesets_response import GetMultipleRulesetsResponse
from datadog_api_client.v2.model.get_multiple_rulesets_request import GetMultipleRulesetsRequest
from datadog_api_client.v2.model.sast_ruleset_response import SastRulesetResponse
from datadog_api_client.v2.model.secret_rule_array import SecretRuleArray
from datadog_api_client.v2.model.analysis_response import AnalysisResponse
from datadog_api_client.v2.model.analysis_request import AnalysisRequest
from datadog_api_client.v2.model.get_ast_response import GetAstResponse
from datadog_api_client.v2.model.get_ast_request import GetAstRequest
from datadog_api_client.v2.model.node_types_response import NodeTypesResponse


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

        self._attach_case_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/cases/{case_id}",
                "operation_id": "attach_case",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "case_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "case_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AttachCaseRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._attach_jira_issue_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/jira_issues",
                "operation_id": "attach_jira_issue",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AttachJiraIssueRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._attach_linear_issue_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/linear_issues",
                "operation_id": "attach_linear_issue",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AttachLinearIssueRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._attach_service_now_ticket_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/servicenow_tickets",
                "operation_id": "attach_service_now_ticket",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AttachServiceNowTicketRequest,),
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

        self._batch_get_security_monitoring_rule_health_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleHealthListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/health/batch",
                "operation_id": "batch_get_security_monitoring_rule_health",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleHealthBatchGetRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._batch_record_security_monitoring_rule_hygiene_actions_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleHygieneActionListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/hygiene/actions/batch",
                "operation_id": "batch_record_security_monitoring_rule_hygiene_actions",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityMonitoringRuleHygieneActionBatchRequest,),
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

        self._create_cases_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponseArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/cases",
                "operation_id": "create_cases",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateCaseRequestArray,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_custom_framework_endpoint = _Endpoint(
            settings={
                "response_type": (CreateCustomFrameworkResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloud_security_management/custom_frameworks",
                "operation_id": "create_custom_framework",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateCustomFrameworkRequest,),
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

        self._create_jira_issues_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponseArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/jira_issues",
                "operation_id": "create_jira_issues",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateJiraIssueRequestArray,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_linear_issues_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponseArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/linear_issues",
                "operation_id": "create_linear_issues",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateLinearIssueRequestArray,),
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

        self._create_security_findings_automation_due_date_rule_endpoint = _Endpoint(
            settings={
                "response_type": (DueDateRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/due_date_rules",
                "operation_id": "create_security_findings_automation_due_date_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (DueDateRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_findings_automation_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": (InboxRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/inbox_rules",
                "operation_id": "create_security_findings_automation_inbox_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (InboxRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_findings_automation_mute_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MuteRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/mute_rules",
                "operation_id": "create_security_findings_automation_mute_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (MuteRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_findings_automation_severity_modifier_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SeverityModifierRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/severity_modifier_rules",
                "operation_id": "create_security_findings_automation_severity_modifier_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SeverityModifierRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_findings_automation_ticket_creation_rule_endpoint = _Endpoint(
            settings={
                "response_type": (TicketCreationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/ticket_creation_rules",
                "operation_id": "create_security_findings_automation_ticket_creation_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TicketCreationRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_findings_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (FindingNotificationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/notification_rules",
                "operation_id": "create_security_findings_notification_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateFindingNotificationRuleRequest,),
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

        self._create_service_now_tickets_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponseArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/servicenow_tickets",
                "operation_id": "create_service_now_tickets",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateServiceNowTicketRequestArray,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_signal_grouping_strategy_endpoint = _Endpoint(
            settings={
                "response_type": (SignalGroupingStrategyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signal_grouping/strategies",
                "operation_id": "create_signal_grouping_strategy",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SignalGroupingStrategyCreateRequest,),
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

        self._create_static_analysis_ast_endpoint = _Endpoint(
            settings={
                "response_type": (GetAstResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/static-analysis-server/get-ast",
                "operation_id": "create_static_analysis_ast",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (GetAstRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_static_analysis_server_analysis_endpoint = _Endpoint(
            settings={
                "response_type": (AnalysisResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/static-analysis-server/analyze",
                "operation_id": "create_static_analysis_server_analysis",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AnalysisRequest,),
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

        self._delete_custom_framework_endpoint = _Endpoint(
            settings={
                "response_type": (DeleteCustomFrameworkResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloud_security_management/custom_frameworks/{handle}/{version}",
                "operation_id": "delete_custom_framework",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "handle": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "handle",
                    "location": "path",
                },
                "version": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "version",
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

        self._delete_security_findings_automation_due_date_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/due_date_rules/{rule_id}",
                "operation_id": "delete_security_findings_automation_due_date_rule",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_findings_automation_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/inbox_rules/{rule_id}",
                "operation_id": "delete_security_findings_automation_inbox_rule",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_findings_automation_mute_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/mute_rules/{rule_id}",
                "operation_id": "delete_security_findings_automation_mute_rule",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_findings_automation_severity_modifier_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/severity_modifier_rules/{rule_id}",
                "operation_id": "delete_security_findings_automation_severity_modifier_rule",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_findings_automation_ticket_creation_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/ticket_creation_rules/{rule_id}",
                "operation_id": "delete_security_findings_automation_ticket_creation_rule",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_findings_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/notification_rules/{notification_rule_id}",
                "operation_id": "delete_security_findings_notification_rule",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "notification_rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "notification_rule_id",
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

        self._delete_signal_grouping_strategy_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signal_grouping/strategies/{strategy_id}",
                "operation_id": "delete_signal_grouping_strategy",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "strategy_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "strategy_id",
                    "location": "path",
                },
                "version": {
                    "required": True,
                    "validation": {
                        "inclusive_maximum": 2147483647,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "version",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_signal_grouping_strategy_configuration_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signal_grouping/strategies/{strategy_id}/configuration",
                "operation_id": "delete_signal_grouping_strategy_configuration",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "strategy_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "strategy_id",
                    "location": "path",
                },
                "version": {
                    "required": True,
                    "validation": {
                        "inclusive_maximum": 2147483647,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "version",
                    "location": "query",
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

        self._detach_case_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/cases",
                "operation_id": "detach_case",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (DetachCaseRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._disable_security_findings_automation_default_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": (DefaultInboxRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/default_inbox_rules/{rule_id}/disable",
                "operation_id": "disable_security_findings_automation_default_inbox_rule",
                "http_method": "POST",
                "version": "v2",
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

        self._edit_security_monitoring_signal_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringSignalTriageUpdateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signals/{signal_id}/update",
                "operation_id": "edit_security_monitoring_signal",
                "http_method": "PATCH",
                "version": "v2",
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

        self._enable_security_findings_automation_default_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": (DefaultInboxRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/default_inbox_rules/{rule_id}/enable",
                "operation_id": "enable_security_findings_automation_default_inbox_rule",
                "http_method": "POST",
                "version": "v2",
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

        self._export_security_monitoring_terraform_resource_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringTerraformExportResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/terraform/{resource_type}/{resource_id}",
                "operation_id": "export_security_monitoring_terraform_resource",
                "http_method": "GET",
                "version": "v2",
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

        self._get_custom_framework_endpoint = _Endpoint(
            settings={
                "response_type": (GetCustomFrameworkResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloud_security_management/custom_frameworks/{handle}/{version}",
                "operation_id": "get_custom_framework",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "handle": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "handle",
                    "location": "path",
                },
                "version": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "version",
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
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_finding_endpoint = _Endpoint(
            settings={
                "response_type": (GetFindingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/posture_management/findings/{finding_id}",
                "operation_id": "get_finding",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "finding_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "finding_id",
                    "location": "path",
                },
                "snapshot_timestamp": {
                    "validation": {
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "snapshot_timestamp",
                    "location": "query",
                },
            },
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

        self._get_resource_evaluation_filters_endpoint = _Endpoint(
            settings={
                "response_type": (GetResourceEvaluationFiltersResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloud_security_management/resource_filters",
                "operation_id": "get_resource_evaluation_filters",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "cloud_provider": {
                    "openapi_types": (str,),
                    "attribute": "cloud_provider",
                    "location": "query",
                },
                "account_id": {
                    "openapi_types": (str,),
                    "attribute": "account_id",
                    "location": "query",
                },
                "skip_cache": {
                    "openapi_types": (bool,),
                    "attribute": "skip_cache",
                    "location": "query",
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

        self._get_sbom_endpoint = _Endpoint(
            settings={
                "response_type": (GetSBOMResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/sboms/{asset_type}",
                "operation_id": "get_sbom",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "asset_type": {
                    "required": True,
                    "openapi_types": (AssetType,),
                    "attribute": "asset_type",
                    "location": "path",
                },
                "filter_asset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "filter[asset_name]",
                    "location": "query",
                },
                "filter_repo_digest": {
                    "openapi_types": (str,),
                    "attribute": "filter[repo_digest]",
                    "location": "query",
                },
                "ext_format": {
                    "openapi_types": (SBOMFormat,),
                    "attribute": "ext:format",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_secrets_rules_endpoint = _Endpoint(
            settings={
                "response_type": (SecretRuleArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/secrets/rules",
                "operation_id": "get_secrets_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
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

        self._get_security_findings_automation_default_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": (DefaultInboxRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/default_inbox_rules/{rule_id}",
                "operation_id": "get_security_findings_automation_default_inbox_rule",
                "http_method": "GET",
                "version": "v2",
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

        self._get_security_findings_automation_due_date_rule_endpoint = _Endpoint(
            settings={
                "response_type": (DueDateRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/due_date_rules/{rule_id}",
                "operation_id": "get_security_findings_automation_due_date_rule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_findings_automation_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": (InboxRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/inbox_rules/{rule_id}",
                "operation_id": "get_security_findings_automation_inbox_rule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_findings_automation_mute_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MuteRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/mute_rules/{rule_id}",
                "operation_id": "get_security_findings_automation_mute_rule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_findings_automation_severity_modifier_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SeverityModifierRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/severity_modifier_rules/{rule_id}",
                "operation_id": "get_security_findings_automation_severity_modifier_rule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_findings_automation_ticket_creation_rule_endpoint = _Endpoint(
            settings={
                "response_type": (TicketCreationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/ticket_creation_rules/{rule_id}",
                "operation_id": "get_security_findings_automation_ticket_creation_rule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_findings_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (FindingNotificationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/notification_rules/{notification_rule_id}",
                "operation_id": "get_security_findings_notification_rule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "notification_rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "notification_rule_id",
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

        self._get_security_monitoring_rule_health_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleHealthResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/{rule_id}/health",
                "operation_id": "get_security_monitoring_rule_health",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "include_log_counts": {
                    "openapi_types": (bool,),
                    "attribute": "includeLogCounts",
                    "location": "query",
                },
                "include_field_gates": {
                    "openapi_types": (bool,),
                    "attribute": "includeFieldGates",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_monitoring_rule_hygiene_action_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleHygieneActionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/{rule_id}/hygiene/actions",
                "operation_id": "get_security_monitoring_rule_hygiene_action",
                "http_method": "GET",
                "version": "v2",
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

        self._get_signal_grouping_strategy_endpoint = _Endpoint(
            settings={
                "response_type": (SignalGroupingStrategyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signal_grouping/strategies/{strategy_id}",
                "operation_id": "get_signal_grouping_strategy",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "strategy_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "strategy_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_signal_grouping_strategy_configuration_endpoint = _Endpoint(
            settings={
                "response_type": (SignalGroupingStrategyConfigurationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signal_grouping/strategies/{strategy_id}/configuration",
                "operation_id": "get_signal_grouping_strategy_configuration",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "strategy_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "strategy_id",
                    "location": "path",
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

        self._get_static_analysis_default_rulesets_endpoint = _Endpoint(
            settings={
                "response_type": (DefaultRulesetsPerLanguageResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/default-rulesets/{language}",
                "operation_id": "get_static_analysis_default_rulesets",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "language": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "language",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_static_analysis_node_types_endpoint = _Endpoint(
            settings={
                "response_type": (NodeTypesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/static-analysis-server/node-types/{language}",
                "operation_id": "get_static_analysis_node_types",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "language": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "language",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_static_analysis_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": (SastRulesetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/rulesets/{ruleset_name}",
                "operation_id": "get_static_analysis_ruleset",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "include_tests": {
                    "openapi_types": (bool,),
                    "attribute": "include_tests",
                    "location": "query",
                },
                "include_testing_rules": {
                    "openapi_types": (bool,),
                    "attribute": "include_testing_rules",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_static_analysis_tree_sitter_wasm_endpoint = _Endpoint(
            settings={
                "response_type": (file_type,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/static-analysis-server/tree-sitter-wasm/{file}",
                "operation_id": "get_static_analysis_tree_sitter_wasm",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "file": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "file",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/octet-stream", "application/json"],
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
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._import_security_vulnerabilities_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/vulnerabilities",
                "operation_id": "import_security_vulnerabilities",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CycloneDXBom,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._list_assets_sbo_ms_endpoint = _Endpoint(
            settings={
                "response_type": (ListAssetsSBOMsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/sboms",
                "operation_id": "list_assets_sbo_ms",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_token": {
                    "openapi_types": (str,),
                    "attribute": "page[token]",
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
                "filter_asset_type": {
                    "openapi_types": (AssetType,),
                    "attribute": "filter[asset_type]",
                    "location": "query",
                },
                "filter_asset_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[asset_name]",
                    "location": "query",
                },
                "filter_package_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[package_name]",
                    "location": "query",
                },
                "filter_package_version": {
                    "openapi_types": (str,),
                    "attribute": "filter[package_version]",
                    "location": "query",
                },
                "filter_license_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[license_name]",
                    "location": "query",
                },
                "filter_license_type": {
                    "openapi_types": (SBOMComponentLicenseType,),
                    "attribute": "filter[license_type]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_findings_endpoint = _Endpoint(
            settings={
                "response_type": (ListFindingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/posture_management/findings",
                "operation_id": "list_findings",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "snapshot_timestamp": {
                    "validation": {
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "snapshot_timestamp",
                    "location": "query",
                },
                "page_cursor": {
                    "openapi_types": (str,),
                    "attribute": "page[cursor]",
                    "location": "query",
                },
                "filter_tags": {
                    "openapi_types": (str,),
                    "attribute": "filter[tags]",
                    "location": "query",
                },
                "filter_evaluation_changed_at": {
                    "openapi_types": (str,),
                    "attribute": "filter[evaluation_changed_at]",
                    "location": "query",
                },
                "filter_muted": {
                    "openapi_types": (bool,),
                    "attribute": "filter[muted]",
                    "location": "query",
                },
                "filter_rule_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule_id]",
                    "location": "query",
                },
                "filter_rule_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule_name]",
                    "location": "query",
                },
                "filter_resource_type": {
                    "openapi_types": (str,),
                    "attribute": "filter[resource_type]",
                    "location": "query",
                },
                "filter_resource_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[@resource_id]",
                    "location": "query",
                },
                "filter_discovery_timestamp": {
                    "openapi_types": (str,),
                    "attribute": "filter[discovery_timestamp]",
                    "location": "query",
                },
                "filter_evaluation": {
                    "openapi_types": (FindingEvaluation,),
                    "attribute": "filter[evaluation]",
                    "location": "query",
                },
                "filter_status": {
                    "openapi_types": (FindingStatus,),
                    "attribute": "filter[status]",
                    "location": "query",
                },
                "filter_vulnerability_type": {
                    "openapi_types": ([FindingVulnerabilityType],),
                    "attribute": "filter[vulnerability_type]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "detailed_findings": {
                    "openapi_types": (bool,),
                    "attribute": "detailed_findings",
                    "location": "query",
                },
            },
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

        self._list_multiple_rulesets_endpoint = _Endpoint(
            settings={
                "response_type": (GetMultipleRulesetsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/rulesets",
                "operation_id": "list_multiple_rulesets",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (GetMultipleRulesetsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._list_muted_indicators_endpoint = _Endpoint(
            settings={
                "response_type": (MutedIndicatorsListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/siem/muted-indicators",
                "operation_id": "list_muted_indicators",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "limit": {
                    "validation": {
                        "inclusive_maximum": 500,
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
                "sort": {
                    "openapi_types": (MutedIndicatorSortField,),
                    "attribute": "sort",
                    "location": "query",
                },
                "order": {
                    "openapi_types": (MutedIndicatorSortOrder,),
                    "attribute": "order",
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

        self._list_scanned_assets_metadata_endpoint = _Endpoint(
            settings={
                "response_type": (ScannedAssetsMetadata,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/scanned-assets-metadata",
                "operation_id": "list_scanned_assets_metadata",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_token": {
                    "openapi_types": (str,),
                    "attribute": "page[token]",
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
                "filter_asset_type": {
                    "openapi_types": (CloudAssetType,),
                    "attribute": "filter[asset.type]",
                    "location": "query",
                },
                "filter_asset_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[asset.name]",
                    "location": "query",
                },
                "filter_last_success_origin": {
                    "openapi_types": (str,),
                    "attribute": "filter[last_success.origin]",
                    "location": "query",
                },
                "filter_last_success_env": {
                    "openapi_types": (str,),
                    "attribute": "filter[last_success.env]",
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
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_findings_endpoint = _Endpoint(
            settings={
                "response_type": (ListSecurityFindingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings",
                "operation_id": "list_security_findings",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "page_cursor": {
                    "openapi_types": (str,),
                    "attribute": "page[cursor]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 150,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (SecurityFindingsSort,),
                    "attribute": "sort",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_findings_automation_default_inbox_rules_endpoint = _Endpoint(
            settings={
                "response_type": (DefaultInboxRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/default_inbox_rules",
                "operation_id": "list_security_findings_automation_default_inbox_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_findings_automation_due_date_rules_endpoint = _Endpoint(
            settings={
                "response_type": (DueDateRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/due_date_rules",
                "operation_id": "list_security_findings_automation_due_date_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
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

        self._list_security_findings_automation_inbox_rules_endpoint = _Endpoint(
            settings={
                "response_type": (InboxRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/inbox_rules",
                "operation_id": "list_security_findings_automation_inbox_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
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

        self._list_security_findings_automation_mute_rules_endpoint = _Endpoint(
            settings={
                "response_type": (MuteRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/mute_rules",
                "operation_id": "list_security_findings_automation_mute_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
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

        self._list_security_findings_automation_severity_modifier_rules_endpoint = _Endpoint(
            settings={
                "response_type": (SeverityModifierRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/severity_modifier_rules",
                "operation_id": "list_security_findings_automation_severity_modifier_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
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

        self._list_security_findings_automation_ticket_creation_rules_endpoint = _Endpoint(
            settings={
                "response_type": (TicketCreationRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/ticket_creation_rules",
                "operation_id": "list_security_findings_automation_ticket_creation_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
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

        self._list_security_findings_notification_rules_endpoint = _Endpoint(
            settings={
                "response_type": (FindingNotificationRuleListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/notification_rules",
                "operation_id": "list_security_findings_notification_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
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

        self._list_security_monitoring_batch_migration_resources_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringBatchMigrationResourcesListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/batch-migrations/{batch_id}/resources",
                "operation_id": "list_security_monitoring_batch_migration_resources",
                "http_method": "GET",
                "version": "v2",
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

        self._list_security_monitoring_rule_health_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleHealthListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/health",
                "operation_id": "list_security_monitoring_rule_health",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "status": {
                    "openapi_types": (SecurityMonitoringRuleHealthStatus,),
                    "attribute": "status",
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

        self._list_signal_grouping_strategies_endpoint = _Endpoint(
            settings={
                "response_type": (SignalGroupingStrategyListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signal_grouping/strategies",
                "operation_id": "list_signal_grouping_strategies",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_number": {
                    "validation": {
                        "inclusive_maximum": 2147483647,
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[number]",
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
                "filter_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[name]",
                    "location": "query",
                },
                "filter_strategy_type": {
                    "openapi_types": (SignalGroupingStrategyType,),
                    "attribute": "filter[strategy_type]",
                    "location": "query",
                },
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "filter_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[id]",
                    "location": "query",
                },
                "filter_updated_at_from": {
                    "openapi_types": (datetime,),
                    "attribute": "filter[updated_at][from]",
                    "location": "query",
                },
                "filter_updated_at_to": {
                    "openapi_types": (datetime,),
                    "attribute": "filter[updated_at][to]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (SignalGroupingStrategySort,),
                    "attribute": "sort",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_static_analysis_codegen_rulesets_endpoint = _Endpoint(
            settings={
                "response_type": (SastRulesetsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/codegen/rulesets",
                "operation_id": "list_static_analysis_codegen_rulesets",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_vulnerabilities_endpoint = _Endpoint(
            settings={
                "response_type": (ListVulnerabilitiesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/vulnerabilities",
                "operation_id": "list_vulnerabilities",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_token": {
                    "openapi_types": (str,),
                    "attribute": "page[token]",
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
                "filter_type": {
                    "openapi_types": (VulnerabilityType,),
                    "attribute": "filter[type]",
                    "location": "query",
                },
                "filter_cvss_base_score_op": {
                    "validation": {
                        "inclusive_maximum": 10,
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (float,),
                    "attribute": "filter[cvss.base.score][`$op`]",
                    "location": "query",
                },
                "filter_cvss_base_severity": {
                    "openapi_types": (VulnerabilitySeverity,),
                    "attribute": "filter[cvss.base.severity]",
                    "location": "query",
                },
                "filter_cvss_base_vector": {
                    "openapi_types": (str,),
                    "attribute": "filter[cvss.base.vector]",
                    "location": "query",
                },
                "filter_cvss_datadog_score_op": {
                    "validation": {
                        "inclusive_maximum": 10,
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (float,),
                    "attribute": "filter[cvss.datadog.score][`$op`]",
                    "location": "query",
                },
                "filter_cvss_datadog_severity": {
                    "openapi_types": (VulnerabilitySeverity,),
                    "attribute": "filter[cvss.datadog.severity]",
                    "location": "query",
                },
                "filter_cvss_datadog_vector": {
                    "openapi_types": (str,),
                    "attribute": "filter[cvss.datadog.vector]",
                    "location": "query",
                },
                "filter_status": {
                    "openapi_types": (VulnerabilityStatus,),
                    "attribute": "filter[status]",
                    "location": "query",
                },
                "filter_tool": {
                    "openapi_types": (VulnerabilityTool,),
                    "attribute": "filter[tool]",
                    "location": "query",
                },
                "filter_library_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[library.name]",
                    "location": "query",
                },
                "filter_library_version": {
                    "openapi_types": (str,),
                    "attribute": "filter[library.version]",
                    "location": "query",
                },
                "filter_advisory_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[advisory.id]",
                    "location": "query",
                },
                "filter_risks_exploitation_probability": {
                    "openapi_types": (bool,),
                    "attribute": "filter[risks.exploitation_probability]",
                    "location": "query",
                },
                "filter_risks_poc_exploit_available": {
                    "openapi_types": (bool,),
                    "attribute": "filter[risks.poc_exploit_available]",
                    "location": "query",
                },
                "filter_risks_exploit_available": {
                    "openapi_types": (bool,),
                    "attribute": "filter[risks.exploit_available]",
                    "location": "query",
                },
                "filter_risks_epss_score_op": {
                    "validation": {
                        "inclusive_maximum": 1,
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (float,),
                    "attribute": "filter[risks.epss.score][`$op`]",
                    "location": "query",
                },
                "filter_risks_epss_severity": {
                    "openapi_types": (VulnerabilitySeverity,),
                    "attribute": "filter[risks.epss.severity]",
                    "location": "query",
                },
                "filter_language": {
                    "openapi_types": (str,),
                    "attribute": "filter[language]",
                    "location": "query",
                },
                "filter_ecosystem": {
                    "openapi_types": (VulnerabilityEcosystem,),
                    "attribute": "filter[ecosystem]",
                    "location": "query",
                },
                "filter_code_location_location": {
                    "openapi_types": (str,),
                    "attribute": "filter[code_location.location]",
                    "location": "query",
                },
                "filter_code_location_file_path": {
                    "openapi_types": (str,),
                    "attribute": "filter[code_location.file_path]",
                    "location": "query",
                },
                "filter_code_location_method": {
                    "openapi_types": (str,),
                    "attribute": "filter[code_location.method]",
                    "location": "query",
                },
                "filter_fix_available": {
                    "openapi_types": (bool,),
                    "attribute": "filter[fix_available]",
                    "location": "query",
                },
                "filter_repo_digests": {
                    "openapi_types": (str,),
                    "attribute": "filter[repo_digests]",
                    "location": "query",
                },
                "filter_origin": {
                    "openapi_types": (str,),
                    "attribute": "filter[origin]",
                    "location": "query",
                },
                "filter_running_kernel": {
                    "openapi_types": (bool,),
                    "attribute": "filter[running_kernel]",
                    "location": "query",
                },
                "filter_asset_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[asset.name]",
                    "location": "query",
                },
                "filter_asset_type": {
                    "openapi_types": (AssetType,),
                    "attribute": "filter[asset.type]",
                    "location": "query",
                },
                "filter_asset_version_first": {
                    "openapi_types": (str,),
                    "attribute": "filter[asset.version.first]",
                    "location": "query",
                },
                "filter_asset_version_last": {
                    "openapi_types": (str,),
                    "attribute": "filter[asset.version.last]",
                    "location": "query",
                },
                "filter_asset_repository_url": {
                    "openapi_types": (str,),
                    "attribute": "filter[asset.repository_url]",
                    "location": "query",
                },
                "filter_asset_risks_in_production": {
                    "openapi_types": (bool,),
                    "attribute": "filter[asset.risks.in_production]",
                    "location": "query",
                },
                "filter_asset_risks_under_attack": {
                    "openapi_types": (bool,),
                    "attribute": "filter[asset.risks.under_attack]",
                    "location": "query",
                },
                "filter_asset_risks_is_publicly_accessible": {
                    "openapi_types": (bool,),
                    "attribute": "filter[asset.risks.is_publicly_accessible]",
                    "location": "query",
                },
                "filter_asset_risks_has_privileged_access": {
                    "openapi_types": (bool,),
                    "attribute": "filter[asset.risks.has_privileged_access]",
                    "location": "query",
                },
                "filter_asset_risks_has_access_to_sensitive_data": {
                    "openapi_types": (bool,),
                    "attribute": "filter[asset.risks.has_access_to_sensitive_data]",
                    "location": "query",
                },
                "filter_asset_environments": {
                    "openapi_types": (str,),
                    "attribute": "filter[asset.environments]",
                    "location": "query",
                },
                "filter_asset_teams": {
                    "openapi_types": (str,),
                    "attribute": "filter[asset.teams]",
                    "location": "query",
                },
                "filter_asset_arch": {
                    "openapi_types": (str,),
                    "attribute": "filter[asset.arch]",
                    "location": "query",
                },
                "filter_asset_operating_system_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[asset.operating_system.name]",
                    "location": "query",
                },
                "filter_asset_operating_system_version": {
                    "openapi_types": (str,),
                    "attribute": "filter[asset.operating_system.version]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_vulnerable_assets_endpoint = _Endpoint(
            settings={
                "response_type": (ListVulnerableAssetsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/vulnerable-assets",
                "operation_id": "list_vulnerable_assets",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_token": {
                    "openapi_types": (str,),
                    "attribute": "page[token]",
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
                "filter_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[name]",
                    "location": "query",
                },
                "filter_type": {
                    "openapi_types": (AssetType,),
                    "attribute": "filter[type]",
                    "location": "query",
                },
                "filter_version_first": {
                    "openapi_types": (str,),
                    "attribute": "filter[version.first]",
                    "location": "query",
                },
                "filter_version_last": {
                    "openapi_types": (str,),
                    "attribute": "filter[version.last]",
                    "location": "query",
                },
                "filter_repository_url": {
                    "openapi_types": (str,),
                    "attribute": "filter[repository_url]",
                    "location": "query",
                },
                "filter_risks_in_production": {
                    "openapi_types": (bool,),
                    "attribute": "filter[risks.in_production]",
                    "location": "query",
                },
                "filter_risks_under_attack": {
                    "openapi_types": (bool,),
                    "attribute": "filter[risks.under_attack]",
                    "location": "query",
                },
                "filter_risks_is_publicly_accessible": {
                    "openapi_types": (bool,),
                    "attribute": "filter[risks.is_publicly_accessible]",
                    "location": "query",
                },
                "filter_risks_has_privileged_access": {
                    "openapi_types": (bool,),
                    "attribute": "filter[risks.has_privileged_access]",
                    "location": "query",
                },
                "filter_risks_has_access_to_sensitive_data": {
                    "openapi_types": (bool,),
                    "attribute": "filter[risks.has_access_to_sensitive_data]",
                    "location": "query",
                },
                "filter_environments": {
                    "openapi_types": (str,),
                    "attribute": "filter[environments]",
                    "location": "query",
                },
                "filter_teams": {
                    "openapi_types": (str,),
                    "attribute": "filter[teams]",
                    "location": "query",
                },
                "filter_arch": {
                    "openapi_types": (str,),
                    "attribute": "filter[arch]",
                    "location": "query",
                },
                "filter_operating_system_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[operating_system.name]",
                    "location": "query",
                },
                "filter_operating_system_version": {
                    "openapi_types": (str,),
                    "attribute": "filter[operating_system.version]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._mute_security_findings_endpoint = _Endpoint(
            settings={
                "response_type": (MuteFindingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/mute",
                "operation_id": "mute_security_findings",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (MuteFindingsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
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

        self._record_security_monitoring_rule_hygiene_action_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityMonitoringRuleHygieneActionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/rules/{rule_id}/hygiene/actions",
                "operation_id": "record_security_monitoring_rule_hygiene_action",
                "http_method": "POST",
                "version": "v2",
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
                    "openapi_types": (SecurityMonitoringRuleHygieneActionRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._reorder_security_findings_automation_due_date_rules_endpoint = _Endpoint(
            settings={
                "response_type": (DueDateRuleReorderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/due_date_rules/reorder",
                "operation_id": "reorder_security_findings_automation_due_date_rules",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (DueDateRuleReorderRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._reorder_security_findings_automation_inbox_rules_endpoint = _Endpoint(
            settings={
                "response_type": (InboxRuleReorderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/inbox_rules/reorder",
                "operation_id": "reorder_security_findings_automation_inbox_rules",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (InboxRuleReorderRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._reorder_security_findings_automation_mute_rules_endpoint = _Endpoint(
            settings={
                "response_type": (MuteRuleReorderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/mute_rules/reorder",
                "operation_id": "reorder_security_findings_automation_mute_rules",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (MuteRuleReorderRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._reorder_security_findings_automation_severity_modifier_rules_endpoint = _Endpoint(
            settings={
                "response_type": (SeverityModifierRuleReorderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/severity_modifier_rules/reorder",
                "operation_id": "reorder_security_findings_automation_severity_modifier_rules",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SeverityModifierRuleReorderRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._reorder_security_findings_automation_ticket_creation_rules_endpoint = _Endpoint(
            settings={
                "response_type": (TicketCreationRuleReorderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/ticket_creation_rules/reorder",
                "operation_id": "reorder_security_findings_automation_ticket_creation_rules",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TicketCreationRuleReorderRequest,),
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

        self._search_security_findings_endpoint = _Endpoint(
            settings={
                "response_type": (ListSecurityFindingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/search",
                "operation_id": "search_security_findings",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityFindingsSearchRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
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

        self._send_security_findings_notification_preview_endpoint = _Endpoint(
            settings={
                "response_type": (FindingNotificationPreviewResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/notification_rules/preview",
                "operation_id": "send_security_findings_notification_preview",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (PreviewFindingNotificationRuleRequest,),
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

        self._update_custom_framework_endpoint = _Endpoint(
            settings={
                "response_type": (UpdateCustomFrameworkResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloud_security_management/custom_frameworks/{handle}/{version}",
                "operation_id": "update_custom_framework",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "handle": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "handle",
                    "location": "path",
                },
                "version": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "version",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UpdateCustomFrameworkRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_findings_assignee_endpoint = _Endpoint(
            settings={
                "response_type": (AssigneeResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/assignee",
                "operation_id": "update_findings_assignee",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AssigneeRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_findings_severity_endpoint = _Endpoint(
            settings={
                "response_type": (SeverityOverrideResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/severity",
                "operation_id": "update_findings_severity",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SeverityOverrideRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_resource_evaluation_filters_endpoint = _Endpoint(
            settings={
                "response_type": (UpdateResourceEvaluationFiltersResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloud_security_management/resource_filters",
                "operation_id": "update_resource_evaluation_filters",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (UpdateResourceEvaluationFiltersRequest,),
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

        self._update_security_findings_automation_due_date_rule_endpoint = _Endpoint(
            settings={
                "response_type": (DueDateRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/due_date_rules/{rule_id}",
                "operation_id": "update_security_findings_automation_due_date_rule",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (DueDateRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_findings_automation_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": (InboxRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/inbox_rules/{rule_id}",
                "operation_id": "update_security_findings_automation_inbox_rule",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (InboxRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_findings_automation_mute_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MuteRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/mute_rules/{rule_id}",
                "operation_id": "update_security_findings_automation_mute_rule",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (MuteRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_findings_automation_severity_modifier_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SeverityModifierRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/severity_modifier_rules/{rule_id}",
                "operation_id": "update_security_findings_automation_severity_modifier_rule",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SeverityModifierRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_findings_automation_ticket_creation_rule_endpoint = _Endpoint(
            settings={
                "response_type": (TicketCreationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/ticket_creation_rules/{rule_id}",
                "operation_id": "update_security_findings_automation_ticket_creation_rule",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (TicketCreationRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_findings_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (FindingNotificationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/notification_rules/{notification_rule_id}",
                "operation_id": "update_security_findings_notification_rule",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "notification_rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "notification_rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UpdateFindingNotificationRuleRequest,),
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

        self._update_signal_grouping_strategy_endpoint = _Endpoint(
            settings={
                "response_type": (SignalGroupingStrategyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signal_grouping/strategies/{strategy_id}",
                "operation_id": "update_signal_grouping_strategy",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "strategy_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "strategy_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SignalGroupingStrategyUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_signal_grouping_strategy_configuration_endpoint = _Endpoint(
            settings={
                "response_type": (SignalGroupingStrategyConfigurationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/signal_grouping/strategies/{strategy_id}/configuration",
                "operation_id": "update_signal_grouping_strategy_configuration",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "strategy_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "strategy_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SignalGroupingStrategyConfigurationUpdateRequest,),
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

    def attach_case(
        self,
        case_id: str,
        body: AttachCaseRequest,
    ) -> FindingCaseResponse:
        """Attach security findings to a case.

        Attach security findings to a case.
        Identify the existing Work Management case with the ``case_id`` path parameter, using the case ``id`` or ``key`` that ``SearchCases`` or ``CreateCases`` returns. To open a new case for security findings, use ``CreateCases`` instead.
        You can attach up to 100 security findings per case. Security findings that are already attached to another case will be detached from their previous case and attached to the specified case.

        :param case_id: Unique identifier (UUID) or key (for example, ``PROJ-123`` ) of the case to attach security findings to.
        :type case_id: str
        :type body: AttachCaseRequest
        :rtype: FindingCaseResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["case_id"] = case_id

        kwargs["body"] = body

        return self._attach_case_endpoint.call_with_http_info(**kwargs)

    def attach_jira_issue(
        self,
        body: AttachJiraIssueRequest,
    ) -> FindingCaseResponse:
        """Attach security findings to a Jira issue.

        Attach security findings to a Jira issue by providing the Jira issue URL.
        You can attach up to 100 security findings per Jira issue. If the Jira issue is not linked to any case, this operation will create a case for the security findings and link the Jira issue to the newly created case. To configure the Jira integration, see `Bidirectional ticket syncing with Jira <https://docs.datadoghq.com/security/ticketing_integrations/#bidirectional-ticket-syncing-with-jira>`_. Security findings that are already attached to another Jira issue will be detached from their previous Jira issue and attached to the specified Jira issue.
        Set ``relationships.integration_template`` , ``relationships.project`` , or both. A request that sets neither fails with a ``400`` error. A template that doesn't exist or was deleted fails the request with a ``404`` error, and a template that is for another integration, isn't a case template, or whose Jira space doesn't hold the ticket fails it with a ``400`` error.

        :type body: AttachJiraIssueRequest
        :rtype: FindingCaseResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._attach_jira_issue_endpoint.call_with_http_info(**kwargs)

    def attach_linear_issue(
        self,
        body: AttachLinearIssueRequest,
    ) -> FindingCaseResponse:
        """Attach security findings to a Linear issue.

        Attach security findings to a Linear issue by providing the Linear issue URL.
        You can attach up to 100 security findings per Linear issue. If the Linear issue is not linked to any case, this operation will create a case for the security findings and link the Linear issue to the newly created case. Security findings that are already attached to another Linear issue will be detached from their previous Linear issue and attached to the specified Linear issue.
        Set ``relationships.integration_template`` , ``relationships.project`` , or both. A request that sets neither fails with a ``400`` error. A template that doesn't exist or was deleted fails the request with a ``404`` error, and a template that is for another integration, isn't a case template, or whose Linear team doesn't hold the ticket fails it with a ``400`` error.

        :type body: AttachLinearIssueRequest
        :rtype: FindingCaseResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._attach_linear_issue_endpoint.call_with_http_info(**kwargs)

    def attach_service_now_ticket(
        self,
        body: AttachServiceNowTicketRequest,
    ) -> FindingCaseResponse:
        """Attach security findings to a ServiceNow ticket.

        Attach security findings to a ServiceNow ticket by providing the ServiceNow ticket URL.
        You can attach up to 100 security findings per ServiceNow ticket. If the ServiceNow ticket is not linked to any case, this operation will create a case for the security findings and link the ServiceNow ticket to the newly created case. Security findings that are already attached to another ServiceNow ticket will be detached from their previous ServiceNow ticket and attached to the specified ServiceNow ticket.
        Set ``relationships.integration_template`` , ``relationships.project`` , or both. A request that sets neither fails with a ``400`` error. A template that doesn't exist or was deleted fails the request with a ``404`` error, and a template that is for another integration, isn't a case template, or whose ServiceNow instance doesn't hold the ticket fails it with a ``400`` error.

        :type body: AttachServiceNowTicketRequest
        :rtype: FindingCaseResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._attach_service_now_ticket_endpoint.call_with_http_info(**kwargs)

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

    def batch_get_security_monitoring_rule_health(
        self,
        body: SecurityMonitoringRuleHealthBatchGetRequest,
    ) -> SecurityMonitoringRuleHealthListResponse:
        """Get the health of a batch of rules.

        Get the health status of up to 500 Cloud SIEM detection rules, in the order of the
        requested rule IDs. A rule without health data is returned with the status ``UNSUPPORTED``.

        :type body: SecurityMonitoringRuleHealthBatchGetRequest
        :rtype: SecurityMonitoringRuleHealthListResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._batch_get_security_monitoring_rule_health_endpoint.call_with_http_info(**kwargs)

    def batch_record_security_monitoring_rule_hygiene_actions(
        self,
        body: SecurityMonitoringRuleHygieneActionBatchRequest,
    ) -> SecurityMonitoringRuleHygieneActionListResponse:
        """Record hygiene actions for a batch of rules.

        Record a hygiene action for each of up to 500 Cloud SIEM detection rules. Each rule ID
        can appear only once per request. If any rule has no health data, no action is recorded
        and the request fails with a ``404``.

        :type body: SecurityMonitoringRuleHygieneActionBatchRequest
        :rtype: SecurityMonitoringRuleHygieneActionListResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._batch_record_security_monitoring_rule_hygiene_actions_endpoint.call_with_http_info(**kwargs)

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

    def create_cases(
        self,
        body: CreateCaseRequestArray,
    ) -> FindingCaseResponseArray:
        """Create cases for security findings.

        Create cases for security findings.
        To add security findings to a case that already exists, use ``AttachCase`` instead.
        You can create up to 50 cases per request and associate up to 100 security findings per case. Security findings that are already attached to another case will be detached from their previous case and attached to the newly created case.
        An entry that doesn't set ``relationships.project`` creates its case in the Security Findings project ( ``SECFIND`` ), which Datadog creates on first use.

        :type body: CreateCaseRequestArray
        :rtype: FindingCaseResponseArray
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_cases_endpoint.call_with_http_info(**kwargs)

    def create_custom_framework(
        self,
        body: CreateCustomFrameworkRequest,
    ) -> CreateCustomFrameworkResponse:
        """Create a custom framework.

        Create a custom framework.

        :type body: CreateCustomFrameworkRequest
        :rtype: CreateCustomFrameworkResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_custom_framework_endpoint.call_with_http_info(**kwargs)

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

    def create_jira_issues(
        self,
        body: CreateJiraIssueRequestArray,
    ) -> FindingCaseResponseArray:
        """Create Jira issues for security findings.

        Create Jira issues for security findings.
        This operation creates a case in Datadog and a Jira issue linked to that case for bidirectional sync between Datadog and Jira. To configure the Jira integration, see `Bidirectional ticket syncing with Jira <https://docs.datadoghq.com/security/ticketing_integrations/#bidirectional-ticket-syncing-with-jira>`_. You can create up to 50 Jira issues per request and associate up to 100 security findings per Jira issue. Security findings that are already attached to another Jira issue will be detached from their previous Jira issue and attached to the newly created Jira issue.
        Each entry sets ``relationships.integration_template`` , ``relationships.project`` , or both. With a template, the Jira issue is created from the template, otherwise from the project's default Jira integration template. A request with an entry that sets neither fails with a ``400`` error. An entry whose template doesn't exist or was deleted fails with a ``404`` error, and an entry whose template is for another integration or isn't a case template fails with a ``400`` error. The request returns that error only when every entry fails.

        :type body: CreateJiraIssueRequestArray
        :rtype: FindingCaseResponseArray
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_jira_issues_endpoint.call_with_http_info(**kwargs)

    def create_linear_issues(
        self,
        body: CreateLinearIssueRequestArray,
    ) -> FindingCaseResponseArray:
        """Create Linear issues for security findings.

        Create Linear issues for security findings.
        This operation creates a case in Datadog and a Linear issue linked to that case for bidirectional sync between Datadog and Linear. You can create up to 50 Linear issues per request and associate up to 100 security findings per Linear issue. Security findings that are already attached to another Linear issue will be detached from their previous Linear issue and attached to the newly created Linear issue.
        Each entry sets ``relationships.integration_template`` , ``relationships.project`` , or both. With a template, the Linear issue is created from the template, otherwise from the project's default Linear integration template. A request with an entry that sets neither fails with a ``400`` error. An entry whose template doesn't exist or was deleted fails with a ``404`` error, and an entry whose template is for another integration or isn't a case template fails with a ``400`` error. The request returns that error only when every entry fails.

        :type body: CreateLinearIssueRequestArray
        :rtype: FindingCaseResponseArray
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_linear_issues_endpoint.call_with_http_info(**kwargs)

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

    def create_security_findings_automation_due_date_rule(
        self,
        body: DueDateRuleCreateRequest,
    ) -> DueDateRuleResponse:
        """Create a due date rule.

        Create a due date rule for the current organization.
        The rule sets a due date on every finding that matches ``rule.finding_types`` , ``rule.query`` , and
        a severity listed in ``action.due_days_per_severity``. It applies immediately to new findings;
        Existing findings can take up to two hours to update.
        Datadog adds the new rule to the end of the evaluation order. To move it, use
        ``ReorderSecurityFindingsAutomationDueDateRules``. An organization can have at most 1,000 due date rules;
        creating more fails with a ``422`` error.

        :type body: DueDateRuleCreateRequest
        :rtype: DueDateRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_findings_automation_due_date_rule_endpoint.call_with_http_info(**kwargs)

    def create_security_findings_automation_inbox_rule(
        self,
        body: InboxRuleCreateRequest,
    ) -> InboxRuleResponse:
        """Create an inbox rule.

        Create an inbox rule for the current organization.
        The rule adds every finding that matches ``rule.finding_types`` and ``rule.query`` to the
        Security Inbox. It applies immediately to new findings; existing findings can
        take up to two hours to update. Use inbox rules to surface findings that the Datadog default inbox rules
        ( ``ListSecurityFindingsAutomationDefaultInboxRules`` ) don't cover.
        Datadog adds the new rule to the end of the evaluation order. To move it, use
        ``ReorderSecurityFindingsAutomationInboxRules``. An organization can have at most 1,000 inbox rules;
        creating more fails with a ``422`` error.

        :type body: InboxRuleCreateRequest
        :rtype: InboxRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_findings_automation_inbox_rule_endpoint.call_with_http_info(**kwargs)

    def create_security_findings_automation_mute_rule(
        self,
        body: MuteRuleCreateRequest,
    ) -> MuteRuleResponse:
        """Create a mute rule.

        Create a mute rule for the current organization.
        The rule mutes every finding that matches ``rule.finding_types`` and ``rule.query`` , with the
        reason in ``action.reason`` , until ``action.expire_at`` if set. It applies immediately to
        new findings; existing findings can take up to two hours to update. Use a rule to keep
        muting a class of findings, including ones detected later. To mute or unmute specific
        findings by ID as a one-time action, use ``MuteSecurityFindings`` instead. Mute rules don't change
        manually muted findings.
        Datadog adds the new rule to the end of the evaluation order. To move it, use
        ``ReorderSecurityFindingsAutomationMuteRules``. An organization can have at most 1,000 mute rules;
        creating more fails with a ``422`` error.

        :type body: MuteRuleCreateRequest
        :rtype: MuteRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_findings_automation_mute_rule_endpoint.call_with_http_info(**kwargs)

    def create_security_findings_automation_severity_modifier_rule(
        self,
        body: SeverityModifierRuleCreateRequest,
    ) -> SeverityModifierRuleResponse:
        """Create a severity modifier rule.

        Create a severity modifier rule for the current organization.
        The rule changes the severity of every finding that matches ``rule.finding_types`` and
        ``rule.query``. It applies immediately to new findings; existing findings can
        take up to two hours to update. Use a rule to continuously adjust the severity of a class of findings,
        such as all findings in a development environment. To override the severity of specific
        findings by ID as a one-time action, use ``UpdateFindingsSeverity`` instead. ``UpdateFindingsSeverity`` can't
        override or clear a severity set by a rule.
        Datadog adds the new rule to the end of the evaluation order. To move it, use
        ``ReorderSecurityFindingsAutomationSeverityModifierRules``. An organization can have at most 1,000 severity modifier rules;
        creating more fails with a ``422`` error.

        :type body: SeverityModifierRuleCreateRequest
        :rtype: SeverityModifierRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_findings_automation_severity_modifier_rule_endpoint.call_with_http_info(**kwargs)

    def create_security_findings_automation_ticket_creation_rule(
        self,
        body: TicketCreationRuleCreateRequest,
    ) -> TicketCreationRuleResponse:
        """Create a ticket creation rule.

        Create a ticket creation rule for the current organization.
        The rule automatically creates tickets for new findings that match ``rule.finding_types`` and
        ``rule.query`` , in the project set by ``action.target`` and ``action.project_id``. It doesn't
        create tickets for findings that existed before the rule. Use a rule to create tickets for findings
        continuously as Datadog detects them. To create tickets for specific existing findings, use
        ``CreateJiraIssues`` or ``CreateCases`` instead.
        Datadog adds the new rule to the end of the evaluation order. To move it, use
        ``ReorderSecurityFindingsAutomationTicketCreationRules``. An organization can have at most 1,000 ticket creation rules;
        creating more fails with a ``422`` error.

        :type body: TicketCreationRuleCreateRequest
        :rtype: TicketCreationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_findings_automation_ticket_creation_rule_endpoint.call_with_http_info(**kwargs)

    def create_security_findings_notification_rule(
        self,
        body: CreateFindingNotificationRuleRequest,
    ) -> FindingNotificationRuleResponse:
        """Create a findings notification rule.

        Create a notification rule for security findings and return the created rule. An organization can have at most 1,000 findings notification rules; past that, the request returns 429. Rule names must be unique in the organization (case-insensitive); a duplicate name returns 409. Trial organizations can't use email address targets: the request returns 400.

        :type body: CreateFindingNotificationRuleRequest
        :rtype: FindingNotificationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_findings_notification_rule_endpoint.call_with_http_info(**kwargs)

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

        Create a custom detection rule. A detection rule runs its ``queries`` over a data source
        and generates a security signal when one of its ``cases`` matches. ``type`` picks the rule
        family: ``log_detection`` or ``signal_correlation`` for Cloud SIEM,
        ``application_security`` for App and API Protection and AI Guard, ``workload_security``
        for Workload Protection, and ``cloud_configuration`` for Cloud Security misconfigurations.

        ``queries[].query`` uses the search syntax of the query's data source: log search syntax
        for ``logs`` , and span search syntax for ``spans`` ( ``app_sec_spans`` is deprecated). For
        example, an AI Guard rule can count
        ``@_dd.ai_guard.enabled:1 @ai_guard.action:(DENY OR ABORT)`` on ``spans`` , as the default AI Guard
        rule does, with the tag
        ``ai_guard_rule:true``. Each case sets a ``condition`` over the query names (for example ``a > 3`` ),
        a ``status`` (severity), and ``notifications``. Write notifications as handles such as
        ``@slack-security-alerts`` , ``@team-handle`` , or ``@user@example.com``.
        ``regoRule`` applies only to custom ``cloud_configuration`` rules. Blocking actions in
        ``cases[].actions`` need the App and API Protection write permission.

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

    def create_service_now_tickets(
        self,
        body: CreateServiceNowTicketRequestArray,
    ) -> FindingCaseResponseArray:
        """Create ServiceNow tickets for security findings.

        Create ServiceNow tickets for security findings.
        This operation creates a case in Datadog and a ServiceNow ticket linked to that case for bidirectional sync between Datadog and ServiceNow. You can create up to 50 ServiceNow tickets per request and associate up to 100 security findings per ServiceNow ticket. Security findings that are already attached to another ServiceNow ticket will be detached from their previous ServiceNow ticket and attached to the newly created ServiceNow ticket.
        Each entry sets ``relationships.integration_template`` , ``relationships.project`` , or both. With a template, the ServiceNow ticket is created from the template, otherwise from the project's default ServiceNow integration template. A request with an entry that sets neither fails with a ``400`` error. An entry whose template doesn't exist or was deleted fails with a ``404`` error, and an entry whose template is for another integration or isn't a case template fails with a ``400`` error. The request returns that error only when every entry fails.

        :type body: CreateServiceNowTicketRequestArray
        :rtype: FindingCaseResponseArray
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_service_now_tickets_endpoint.call_with_http_info(**kwargs)

    def create_signal_grouping_strategy(
        self,
        body: SignalGroupingStrategyCreateRequest,
    ) -> SignalGroupingStrategyResponse:
        """Create a user-defined signal grouping strategy.

        Create a user-defined signal grouping strategy. An organization can have up to 50 user-defined strategies. Returns a 400 ``strategy_limit_reached`` error above this limit, and a 403 ``feature_not_enabled`` error when user-defined strategies are not enabled for the organization. The API generates the strategy ID, and sending ``data.id`` returns a 403 error.

        :type body: SignalGroupingStrategyCreateRequest
        :rtype: SignalGroupingStrategyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_signal_grouping_strategy_endpoint.call_with_http_info(**kwargs)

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

    def create_static_analysis_ast(
        self,
        body: GetAstRequest,
    ) -> GetAstResponse:
        """Get AST for source code.

        Parse source code into an abstract syntax tree (AST) for the specified language.

        :type body: GetAstRequest
        :rtype: GetAstResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_static_analysis_ast_endpoint.call_with_http_info(**kwargs)

    def create_static_analysis_server_analysis(
        self,
        body: AnalysisRequest,
    ) -> AnalysisResponse:
        """Analyze code.

        Run static analysis rules against a source code file and return violations found.

        :type body: AnalysisRequest
        :rtype: AnalysisResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_static_analysis_server_analysis_endpoint.call_with_http_info(**kwargs)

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

    def delete_custom_framework(
        self,
        handle: str,
        version: str,
    ) -> DeleteCustomFrameworkResponse:
        """Delete a custom framework.

        Delete a custom framework.

        :param handle: The framework handle
        :type handle: str
        :param version: The framework version
        :type version: str
        :rtype: DeleteCustomFrameworkResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["handle"] = handle

        kwargs["version"] = version

        return self._delete_custom_framework_endpoint.call_with_http_info(**kwargs)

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

    def delete_security_findings_automation_due_date_rule(
        self,
        rule_id: UUID,
    ) -> None:
        """Delete a due date rule.

        Delete a due date rule by ID.
        Deleting the rule removes the due dates it set on findings, unless another due date rule
        matches them. Existing findings can take up to two hours to update. You can't restore a deleted rule. To stop a rule temporarily,
        update it with ``enabled: false`` instead.

        :param rule_id: The ID of the due date rule, as returned by ``ListSecurityFindingsAutomationDueDateRules`` or ``CreateSecurityFindingsAutomationDueDateRule``.
        :type rule_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_findings_automation_due_date_rule_endpoint.call_with_http_info(**kwargs)

    def delete_security_findings_automation_inbox_rule(
        self,
        rule_id: UUID,
    ) -> None:
        """Delete an inbox rule.

        Delete an inbox rule by ID.
        Datadog removes findings that the rule added from the Security Inbox, unless another inbox rule
        matches them. Existing findings can take up to two hours to update.
        You can't restore a deleted rule. To stop a rule temporarily, update it with ``enabled: false``
        instead.

        :param rule_id: The ID of the inbox rule, as returned by ``ListSecurityFindingsAutomationInboxRules`` or ``CreateSecurityFindingsAutomationInboxRule``.
        :type rule_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_findings_automation_inbox_rule_endpoint.call_with_http_info(**kwargs)

    def delete_security_findings_automation_mute_rule(
        self,
        rule_id: UUID,
    ) -> None:
        """Delete a mute rule.

        Delete a mute rule by ID.
        Datadog unmutes findings that the rule muted, unless another mute rule matches them. Manually
        muted findings stay muted. Existing findings can take up to two hours to update.
        You can't restore a deleted rule. To stop a rule temporarily, update it with ``enabled: false``
        instead. Disabling a rule has the same effect on findings as deleting it.

        :param rule_id: The ID of the mute rule, as returned by ``ListSecurityFindingsAutomationMuteRules`` or ``CreateSecurityFindingsAutomationMuteRule``.
        :type rule_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_findings_automation_mute_rule_endpoint.call_with_http_info(**kwargs)

    def delete_security_findings_automation_severity_modifier_rule(
        self,
        rule_id: UUID,
    ) -> None:
        """Delete a severity modifier rule.

        Delete a severity modifier rule by ID.
        Unresolved findings whose severity the rule changed go back to their Datadog severity, unless
        another severity modifier rule matches them. Resolved findings keep the severity they had.
        Existing findings can take up to two hours to update.
        You can't restore a deleted rule. To stop a rule temporarily, update it with ``enabled: false``
        instead.

        :param rule_id: The ID of the severity modifier rule, as returned by ``ListSecurityFindingsAutomationSeverityModifierRules`` or ``CreateSecurityFindingsAutomationSeverityModifierRule``.
        :type rule_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_findings_automation_severity_modifier_rule_endpoint.call_with_http_info(**kwargs)

    def delete_security_findings_automation_ticket_creation_rule(
        self,
        rule_id: UUID,
    ) -> None:
        """Delete a ticket creation rule.

        Delete a ticket creation rule by ID.
        Tickets that the rule already created stay attached to their findings and aren't deleted.
        You can't restore a deleted rule. To stop a rule temporarily, update it with
        ``enabled: false`` instead.

        :param rule_id: The ID of the ticket creation rule, as returned by ``ListSecurityFindingsAutomationTicketCreationRules`` or ``CreateSecurityFindingsAutomationTicketCreationRule``.
        :type rule_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_findings_automation_ticket_creation_rule_endpoint.call_with_http_info(**kwargs)

    def delete_security_findings_notification_rule(
        self,
        notification_rule_id: str,
    ) -> None:
        """Delete a findings notification rule.

        Delete a notification rule for security findings.

        :param notification_rule_id: The ID of the notification rule, as returned in ``data[].id`` by ``ListSecurityFindingsNotificationRules`` or ``CreateSecurityFindingsNotificationRule``.
        :type notification_rule_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["notification_rule_id"] = notification_rule_id

        return self._delete_security_findings_notification_rule_endpoint.call_with_http_info(**kwargs)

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

    def delete_signal_grouping_strategy(
        self,
        strategy_id: str,
        version: int,
    ) -> None:
        """Delete a user-defined signal grouping strategy.

        Delete a user-defined signal grouping strategy. Returns a 400 ``operation_not_supported`` error for a system-defined strategy.

        :param strategy_id: The identifier of the signal grouping strategy.
        :type strategy_id: str
        :param version: The current stored strategy version.
        :type version: int
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["strategy_id"] = strategy_id

        kwargs["version"] = version

        return self._delete_signal_grouping_strategy_endpoint.call_with_http_info(**kwargs)

    def delete_signal_grouping_strategy_configuration(
        self,
        strategy_id: str,
        version: int,
    ) -> None:
        """Reset a signal grouping strategy configuration.

        Delete the stored configuration of a signal grouping strategy, so it uses the default values again. Returns a 204 response when no configuration is stored. Only system-defined strategies have a configuration. For a user-defined strategy, set ``spec.related.lookback`` on the strategy instead.

        :param strategy_id: The identifier of the signal grouping strategy.
        :type strategy_id: str
        :param version: The current stored configuration version.
        :type version: int
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["strategy_id"] = strategy_id

        kwargs["version"] = version

        return self._delete_signal_grouping_strategy_configuration_endpoint.call_with_http_info(**kwargs)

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

    def detach_case(
        self,
        body: DetachCaseRequest,
    ) -> None:
        """Detach security findings from their case.

        Detach security findings from their case.
        This operation dissociates security findings from their associated cases without deleting the cases themselves. List the security findings to detach in ``data.relationships.findings``. The API detaches each one from its current case, so you don't need to pass a case ID. You can detach security findings from multiple different cases in a single request, with a limit of 100 security findings per request. Security findings that are not currently attached to any case will be ignored.

        :type body: DetachCaseRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._detach_case_endpoint.call_with_http_info(**kwargs)

    def disable_security_findings_automation_default_inbox_rule(
        self,
        rule_id: str,
    ) -> DefaultInboxRuleResponse:
        """Disable a default inbox rule.

        Disable a default inbox rule for the current organization.
        A disabled default rule stops adding the findings that match its ``rule`` to the Security
        Inbox, and Datadog removes findings it added from the inbox unless another inbox rule matches them.
        Disable a default rule when it doesn't fit how your organization reviews findings. To add your own
        rules, use ``CreateSecurityFindingsAutomationInboxRule``. Only ``enabled``
        changes. Existing findings can take up to two hours to update. To turn it back on, use ``EnableSecurityFindingsAutomationDefaultInboxRule``.

        :param rule_id: The ID of the default inbox rule.
            Known default rule IDs include: ``identity_risk_default_rule`` ,
            ``secret_default_rule`` , ``library_vulnerability_default_rule`` ,
            ``attack_path_default_rule`` , ``host_and_container_vulnerability_default_rule`` ,
            ``runtime_code_vulnerability_default_rule`` , ``iac_misconfiguration_default_rule`` ,
            and ``misconfiguration_default_rule``. Datadog can add new default rules
            over time.
        :type rule_id: str
        :rtype: DefaultInboxRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._disable_security_findings_automation_default_inbox_rule_endpoint.call_with_http_info(**kwargs)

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

    def enable_security_findings_automation_default_inbox_rule(
        self,
        rule_id: str,
    ) -> DefaultInboxRuleResponse:
        """Enable a default inbox rule.

        Enable a default inbox rule for the current organization.
        An enabled default rule adds the findings that match its ``rule`` to the Security Inbox.
        Default rules are enabled unless the organization disabled them. Only ``enabled`` changes;
        the rule's ``name`` , ``rule`` , and ``action`` stay managed by Datadog. Existing findings can take up to two hours to update.
        To turn it off again, use
        ``DisableSecurityFindingsAutomationDefaultInboxRule``.

        :param rule_id: The ID of the default inbox rule.
            Known default rule IDs include: ``identity_risk_default_rule`` ,
            ``secret_default_rule`` , ``library_vulnerability_default_rule`` ,
            ``attack_path_default_rule`` , ``host_and_container_vulnerability_default_rule`` ,
            ``runtime_code_vulnerability_default_rule`` , ``iac_misconfiguration_default_rule`` ,
            and ``misconfiguration_default_rule``. Datadog can add new default rules
            over time.
        :type rule_id: str
        :rtype: DefaultInboxRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._enable_security_findings_automation_default_inbox_rule_endpoint.call_with_http_info(**kwargs)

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

        This endpoint requires the ``aws_configuration_read`` permission and either the ``siem_entities_read`` or
        ``siem_entities_admin`` permission.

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

    def get_custom_framework(
        self,
        handle: str,
        version: str,
    ) -> GetCustomFrameworkResponse:
        """Get a custom framework.

        Get a custom framework.

        :param handle: The framework handle
        :type handle: str
        :param version: The framework version
        :type version: str
        :rtype: GetCustomFrameworkResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["handle"] = handle

        kwargs["version"] = version

        return self._get_custom_framework_endpoint.call_with_http_info(**kwargs)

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

        This endpoint requires the ``azure_configuration_read`` permission and either the ``siem_entities_read`` or
        ``siem_entities_admin`` permission.

        :rtype: SecurityMonitoringEntraIdAzureAppRegistrationsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_entra_id_azure_app_registrations_endpoint.call_with_http_info(**kwargs)

    def get_finding(
        self,
        finding_id: str,
        *,
        snapshot_timestamp: Union[int, UnsetType] = unset,
    ) -> GetFindingResponse:
        """Get a finding.

        Returns a single finding with message and resource configuration.

        :param finding_id: The ID of the finding.
        :type finding_id: str
        :param snapshot_timestamp: Return the finding for a given snapshot of time (Unix ms).
        :type snapshot_timestamp: int, optional
        :rtype: GetFindingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["finding_id"] = finding_id

        if snapshot_timestamp is not unset:
            kwargs["snapshot_timestamp"] = snapshot_timestamp

        return self._get_finding_endpoint.call_with_http_info(**kwargs)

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

        To identify the group, use the ``id`` that the
        `search remediation groups endpoint <https://docs.datadoghq.com/api/latest/security-monitoring/#search-remediation-groups>`_
        returns for it.

        The group has the same attributes as in a search, with these differences:

        * The group's case is always added to ``included``.
        * Its owner lists include up to 100 owners instead of 5.
        * When the group has no open findings left, its counts and its details object cover its auto-closed findings.
        * When the group has no findings left, open or auto-closed, but has a case, it is returned with zero counts.
          Its details object has zero counts and no ``target_version``.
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

    def get_resource_evaluation_filters(
        self,
        *,
        cloud_provider: Union[str, UnsetType] = unset,
        account_id: Union[str, UnsetType] = unset,
        skip_cache: Union[bool, UnsetType] = unset,
    ) -> GetResourceEvaluationFiltersResponse:
        """List resource filters.

        List resource filters.

        :param cloud_provider: Filter resource filters by cloud provider (e.g. aws, gcp, azure).
        :type cloud_provider: str, optional
        :param account_id: Filter resource filters by cloud provider account ID. This parameter is only valid when provider is specified.
        :type account_id: str, optional
        :param skip_cache: Skip cache for resource filters.
        :type skip_cache: bool, optional
        :rtype: GetResourceEvaluationFiltersResponse
        """
        kwargs: Dict[str, Any] = {}
        if cloud_provider is not unset:
            kwargs["cloud_provider"] = cloud_provider

        if account_id is not unset:
            kwargs["account_id"] = account_id

        if skip_cache is not unset:
            kwargs["skip_cache"] = skip_cache

        return self._get_resource_evaluation_filters_endpoint.call_with_http_info(**kwargs)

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

    def get_sbom(
        self,
        asset_type: AssetType,
        filter_asset_name: str,
        *,
        filter_repo_digest: Union[str, UnsetType] = unset,
        ext_format: Union[SBOMFormat, UnsetType] = unset,
    ) -> GetSBOMResponse:
        """Get SBOM.

        Get a single SBOM related to an asset by its type and name.

        :param asset_type: The type of the asset for the SBOM request.
        :type asset_type: AssetType
        :param filter_asset_name: The name of the asset for the SBOM request.
        :type filter_asset_name: str
        :param filter_repo_digest: The container image ``repo_digest`` for the SBOM request. When the requested asset type is 'Image', this filter is mandatory.
        :type filter_repo_digest: str, optional
        :param ext_format: The standard of the SBOM.
        :type ext_format: SBOMFormat, optional
        :rtype: GetSBOMResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["asset_type"] = asset_type

        kwargs["filter_asset_name"] = filter_asset_name

        if filter_repo_digest is not unset:
            kwargs["filter_repo_digest"] = filter_repo_digest

        if ext_format is not unset:
            kwargs["ext_format"] = ext_format

        return self._get_sbom_endpoint.call_with_http_info(**kwargs)

    def get_secrets_rules(
        self,
    ) -> SecretRuleArray:
        """Returns a list of Secrets rules.

        Returns a list of Secrets rules with ID, Pattern, Description, Priority, and SDS ID.

        :rtype: SecretRuleArray
        """
        kwargs: Dict[str, Any] = {}
        return self._get_secrets_rules_endpoint.call_with_http_info(**kwargs)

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

    def get_security_findings_automation_default_inbox_rule(
        self,
        rule_id: str,
    ) -> DefaultInboxRuleResponse:
        """Get a default inbox rule.

        Get the details of a default inbox rule by ID.
        Datadog manages default inbox rules. Their name, rule, and action are
        read-only, and each organization can change only whether they are enabled.

        :param rule_id: The ID of the default inbox rule.
            Known default rule IDs include: ``identity_risk_default_rule`` ,
            ``secret_default_rule`` , ``library_vulnerability_default_rule`` ,
            ``attack_path_default_rule`` , ``host_and_container_vulnerability_default_rule`` ,
            ``runtime_code_vulnerability_default_rule`` , ``iac_misconfiguration_default_rule`` ,
            and ``misconfiguration_default_rule``. Datadog can add new default rules
            over time.
        :type rule_id: str
        :rtype: DefaultInboxRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_findings_automation_default_inbox_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_automation_due_date_rule(
        self,
        rule_id: UUID,
    ) -> DueDateRuleResponse:
        """Get a due date rule.

        Get the details of a due date rule by ID.

        :param rule_id: The ID of the due date rule, as returned by ``ListSecurityFindingsAutomationDueDateRules`` or ``CreateSecurityFindingsAutomationDueDateRule``.
        :type rule_id: UUID
        :rtype: DueDateRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_findings_automation_due_date_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_automation_inbox_rule(
        self,
        rule_id: UUID,
    ) -> InboxRuleResponse:
        """Get an inbox rule.

        Get the details of an inbox rule by ID.

        :param rule_id: The ID of the inbox rule, as returned by ``ListSecurityFindingsAutomationInboxRules`` or ``CreateSecurityFindingsAutomationInboxRule``.
        :type rule_id: UUID
        :rtype: InboxRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_findings_automation_inbox_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_automation_mute_rule(
        self,
        rule_id: UUID,
    ) -> MuteRuleResponse:
        """Get a mute rule.

        Get the details of a mute rule by ID.

        :param rule_id: The ID of the mute rule, as returned by ``ListSecurityFindingsAutomationMuteRules`` or ``CreateSecurityFindingsAutomationMuteRule``.
        :type rule_id: UUID
        :rtype: MuteRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_findings_automation_mute_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_automation_severity_modifier_rule(
        self,
        rule_id: UUID,
    ) -> SeverityModifierRuleResponse:
        """Get a severity modifier rule.

        Get the details of a severity modifier rule by ID.

        :param rule_id: The ID of the severity modifier rule, as returned by ``ListSecurityFindingsAutomationSeverityModifierRules`` or ``CreateSecurityFindingsAutomationSeverityModifierRule``.
        :type rule_id: UUID
        :rtype: SeverityModifierRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_findings_automation_severity_modifier_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_automation_ticket_creation_rule(
        self,
        rule_id: UUID,
    ) -> TicketCreationRuleResponse:
        """Get a ticket creation rule.

        Get the details of a ticket creation rule by ID.

        :param rule_id: The ID of the ticket creation rule, as returned by ``ListSecurityFindingsAutomationTicketCreationRules`` or ``CreateSecurityFindingsAutomationTicketCreationRule``.
        :type rule_id: UUID
        :rtype: TicketCreationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_findings_automation_ticket_creation_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_notification_rule(
        self,
        notification_rule_id: str,
    ) -> FindingNotificationRuleResponse:
        """Get a findings notification rule.

        Get the details of a notification rule for security findings.

        :param notification_rule_id: The ID of the notification rule, as returned in ``data[].id`` by ``ListSecurityFindingsNotificationRules`` or ``CreateSecurityFindingsNotificationRule``.
        :type notification_rule_id: str
        :rtype: FindingNotificationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["notification_rule_id"] = notification_rule_id

        return self._get_security_findings_notification_rule_endpoint.call_with_http_info(**kwargs)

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

        Get a detection rule's full definition, including its queries, cases, options, and
        tags. Take ``rule_id`` from ``ListSecurityMonitoringRules`` , or from
        the ``workflow.rule.id`` attribute of a security signal.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :rtype: SecurityMonitoringRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_monitoring_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_rule_health(
        self,
        rule_id: str,
        *,
        include_log_counts: Union[bool, UnsetType] = unset,
        include_field_gates: Union[bool, UnsetType] = unset,
    ) -> SecurityMonitoringRuleHealthResponse:
        """Get a rule's health.

        Get the health detail of a Cloud SIEM detection rule, including the presence of each
        field the rule's queries rely on. The status reflects any ``MUTED`` or ``ACK`` hygiene
        action recorded on the rule.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :param include_log_counts: Set to ``true`` to include each field's 30-day log count history ( ``logCounts`` ) in ``fieldPresence``.
        :type include_log_counts: bool, optional
        :param include_field_gates: Set to ``true`` to include each field's drift gates ( ``gates`` ) in ``fieldPresence``.
        :type include_field_gates: bool, optional
        :rtype: SecurityMonitoringRuleHealthResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        if include_log_counts is not unset:
            kwargs["include_log_counts"] = include_log_counts

        if include_field_gates is not unset:
            kwargs["include_field_gates"] = include_field_gates

        return self._get_security_monitoring_rule_health_endpoint.call_with_http_info(**kwargs)

    def get_security_monitoring_rule_hygiene_action(
        self,
        rule_id: str,
    ) -> SecurityMonitoringRuleHygieneActionResponse:
        """Get a rule's hygiene action.

        Get the latest hygiene action recorded on a Cloud SIEM detection rule. A rule without
        any recorded action is returned with the action ``NO_ACTION``.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :rtype: SecurityMonitoringRuleHygieneActionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_monitoring_rule_hygiene_action_endpoint.call_with_http_info(**kwargs)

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

    def get_signal_grouping_strategy(
        self,
        strategy_id: str,
    ) -> SignalGroupingStrategyResponse:
        """Get a signal grouping strategy.

        Get a signal grouping strategy by its ID. Works for both system and user-defined strategies.

        :param strategy_id: The identifier of the signal grouping strategy.
        :type strategy_id: str
        :rtype: SignalGroupingStrategyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["strategy_id"] = strategy_id

        return self._get_signal_grouping_strategy_endpoint.call_with_http_info(**kwargs)

    def get_signal_grouping_strategy_configuration(
        self,
        strategy_id: str,
    ) -> SignalGroupingStrategyConfigurationResponse:
        """Get a signal grouping strategy configuration.

        Get the configuration of a signal grouping strategy. When no configuration is stored, returns the default values with ``default`` set to ``true`` and no ``version``. Only system-defined strategies have a configuration. For a user-defined strategy, set ``spec.related.lookback`` on the strategy instead.

        :param strategy_id: The identifier of the signal grouping strategy.
        :type strategy_id: str
        :rtype: SignalGroupingStrategyConfigurationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["strategy_id"] = strategy_id

        return self._get_signal_grouping_strategy_configuration_endpoint.call_with_http_info(**kwargs)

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

    def get_static_analysis_default_rulesets(
        self,
        language: str,
    ) -> DefaultRulesetsPerLanguageResponse:
        """Get default rulesets for a language.

        Get the default SAST ruleset names for a given programming language.

        :param language: The programming language for which to retrieve the default rulesets.
        :type language: str
        :rtype: DefaultRulesetsPerLanguageResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["language"] = language

        return self._get_static_analysis_default_rulesets_endpoint.call_with_http_info(**kwargs)

    def get_static_analysis_node_types(
        self,
        language: str,
    ) -> NodeTypesResponse:
        """Get node types for a language.

        Retrieve tree-sitter node type definitions for a given programming language.

        :param language: The programming language for which to retrieve node type definitions.
        :type language: str
        :rtype: NodeTypesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["language"] = language

        return self._get_static_analysis_node_types_endpoint.call_with_http_info(**kwargs)

    def get_static_analysis_ruleset(
        self,
        ruleset_name: str,
        *,
        include_tests: Union[bool, UnsetType] = unset,
        include_testing_rules: Union[bool, UnsetType] = unset,
    ) -> SastRulesetResponse:
        """Get a SAST ruleset.

        Get a SAST ruleset by name, including all its rules.

        :param ruleset_name: The name of the ruleset to retrieve.
        :type ruleset_name: str
        :param include_tests: When true, test cases for each rule are included in the response.
        :type include_tests: bool, optional
        :param include_testing_rules: When true, rules that are in testing mode are included in the response.
        :type include_testing_rules: bool, optional
        :rtype: SastRulesetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        if include_tests is not unset:
            kwargs["include_tests"] = include_tests

        if include_testing_rules is not unset:
            kwargs["include_testing_rules"] = include_testing_rules

        return self._get_static_analysis_ruleset_endpoint.call_with_http_info(**kwargs)

    def get_static_analysis_tree_sitter_wasm(
        self,
        file: str,
    ) -> file_type:
        """Get tree-sitter WASM file.

        Download the WebAssembly binary for a tree-sitter grammar by file name.

        :param file: The name of the WASM file to download.
        :type file: str
        :rtype: file_type
        """
        kwargs: Dict[str, Any] = {}
        kwargs["file"] = file

        return self._get_static_analysis_tree_sitter_wasm_endpoint.call_with_http_info(**kwargs)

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

    def import_security_vulnerabilities(
        self,
        body: CycloneDXBom,
    ) -> None:
        """Import security vulnerabilities.

        Import security vulnerabilities from an external scanner in CycloneDX 1.5 format.

        The payload is validated against the CycloneDX 1.5 JSON schema and the following
        additional constraints:

        * ``metadata`` , ``metadata.component`` , and ``metadata.component.name`` are required.
        * ``metadata.tools.components`` must contain exactly one element with a ``name`` field.
        * ``components`` cannot be empty. Each component requires ``bom-ref`` , ``type`` , ``name`` , and ``version``.
        * When ``type`` is ``library`` , ``purl`` is required and must be a valid PURL.
        * When ``type`` is ``operating-system`` , ``name`` must be one of the supported OS values:
          ``alma`` , ``alpine`` , ``amazon`` , ``azurelinux`` , ``bottlerocket`` , ``cbl-mariner`` , ``chainguard`` ,
          ``centos`` , ``debian`` , ``fedora`` , ``opensuse`` , ``opensuse-leap`` , ``opensuse-tumbleweed`` ,
          ``oracle`` , ``photon`` , ``redhat`` , ``rocky`` , ``slem`` , ``sles`` , ``ubuntu`` , ``wolfi`` , ``windows`` , ``macos``.
        * ``vulnerabilities`` cannot be empty. Each vulnerability requires ``id`` , exactly one ``ratings`` entry,
          and at least one ``affects`` entry.
        * Each ``affects[].ref`` must match a ``bom-ref`` value in ``components``.

        :type body: CycloneDXBom
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._import_security_vulnerabilities_endpoint.call_with_http_info(**kwargs)

    def list_assets_sbo_ms(
        self,
        *,
        page_token: Union[str, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_asset_type: Union[AssetType, UnsetType] = unset,
        filter_asset_name: Union[str, UnsetType] = unset,
        filter_package_name: Union[str, UnsetType] = unset,
        filter_package_version: Union[str, UnsetType] = unset,
        filter_license_name: Union[str, UnsetType] = unset,
        filter_license_type: Union[SBOMComponentLicenseType, UnsetType] = unset,
    ) -> ListAssetsSBOMsResponse:
        """List assets SBOMs.

        Get a list of assets SBOMs for an organization.

        The ``filter[asset_type]`` parameter is required for initial requests (when no ``page[token]`` is provided).
        Subsequent pages encode the asset type in the pagination token, so ``filter[asset_type]`` is not required
        for paginated requests. Mixing infrastructure asset types ( ``Host`` , ``HostImage`` , ``Image`` , ``ServerlessFunctionCode`` )
        with code asset types ( ``Repository`` , ``Service`` ) in the same request is not supported and returns a 400 error.

        **Pagination**

        Please review the `Pagination section <#pagination>`_ for the "List Vulnerabilities" endpoint.

        **Filtering**

        Please review the `Filtering section <#filtering>`_ for the "List Vulnerabilities" endpoint.

        **Metadata**

        Please review the `Metadata section <#metadata>`_ for the "List Vulnerabilities" endpoint.

        :param page_token: Its value must come from the ``links`` section of the response of the first request. Do not manually edit it.
        :type page_token: str, optional
        :param page_number: The page number to be retrieved. It should be equal to or greater than 1.
        :type page_number: int, optional
        :param filter_asset_type: The type of the assets for the SBOM request. Required for initial requests (when no ``page[token]`` is provided). Infrastructure types ( ``Host`` , ``HostImage`` , ``Image`` , ``ServerlessFunctionCode`` ) and code types ( ``Repository`` , ``Service`` ) cannot be mixed in the same request.
        :type filter_asset_type: AssetType, optional
        :param filter_asset_name: The name of the asset for the SBOM request.
        :type filter_asset_name: str, optional
        :param filter_package_name: The name of the component that is a dependency of an asset.
        :type filter_package_name: str, optional
        :param filter_package_version: The version of the component that is a dependency of an asset.
        :type filter_package_version: str, optional
        :param filter_license_name: The software license name of the component that is a dependency of an asset.
        :type filter_license_name: str, optional
        :param filter_license_type: The software license type of the component that is a dependency of an asset.
        :type filter_license_type: SBOMComponentLicenseType, optional
        :rtype: ListAssetsSBOMsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_token is not unset:
            kwargs["page_token"] = page_token

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_asset_type is not unset:
            kwargs["filter_asset_type"] = filter_asset_type

        if filter_asset_name is not unset:
            kwargs["filter_asset_name"] = filter_asset_name

        if filter_package_name is not unset:
            kwargs["filter_package_name"] = filter_package_name

        if filter_package_version is not unset:
            kwargs["filter_package_version"] = filter_package_version

        if filter_license_name is not unset:
            kwargs["filter_license_name"] = filter_license_name

        if filter_license_type is not unset:
            kwargs["filter_license_type"] = filter_license_type

        return self._list_assets_sbo_ms_endpoint.call_with_http_info(**kwargs)

    def list_findings(
        self,
        *,
        page_limit: Union[int, UnsetType] = unset,
        snapshot_timestamp: Union[int, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        filter_tags: Union[str, UnsetType] = unset,
        filter_evaluation_changed_at: Union[str, UnsetType] = unset,
        filter_muted: Union[bool, UnsetType] = unset,
        filter_rule_id: Union[str, UnsetType] = unset,
        filter_rule_name: Union[str, UnsetType] = unset,
        filter_resource_type: Union[str, UnsetType] = unset,
        filter_resource_id: Union[str, UnsetType] = unset,
        filter_discovery_timestamp: Union[str, UnsetType] = unset,
        filter_evaluation: Union[FindingEvaluation, UnsetType] = unset,
        filter_status: Union[FindingStatus, UnsetType] = unset,
        filter_vulnerability_type: Union[List[FindingVulnerabilityType], UnsetType] = unset,
        detailed_findings: Union[bool, UnsetType] = unset,
    ) -> ListFindingsResponse:
        """List findings.

        Get a list of findings. These include both misconfigurations and identity risks.

        **Note** : To filter and return only identity risks, add the following query parameter: ``?filter[tags]=dd_rule_type:ciem``

        **Filtering**

        Filters can be applied by appending query parameters to the URL.

        * Using a single filter: ``?filter[attribute_key]=attribute_value``
        * Chaining filters: ``?filter[attribute_key]=attribute_value&filter[attribute_key]=attribute_value...``
        * Filtering on tags: ``?filter[tags]=tag_key:tag_value&filter[tags]=tag_key_2:tag_value_2``

        Here, ``attribute_key`` can be any of the filter keys described further below.

        Query parameters of type ``integer`` support comparison operators ( ``>`` , ``>=`` , ``<`` , ``<=`` ). This is particularly useful when filtering by ``evaluation_changed_at`` or ``resource_discovery_timestamp``. For example: ``?filter[evaluation_changed_at]=>20123123121``.

        You can also use the negation operator on strings. For example, use ``filter[resource_type]=-aws*`` to filter for any non-AWS resources.

        The operator must come after the equal sign. For example, to filter with the ``>=`` operator, add the operator after the equal sign: ``filter[evaluation_changed_at]=>=1678809373257``.

        Query parameters must be only among the documented ones and with values of correct types. Duplicated query parameters (e.g. ``filter[status]=low&filter[status]=info`` ) are not allowed.

        **Additional extension fields**

        Additional extension fields are available for some findings.

        The data is available when you include the query parameter ``?detailed_findings=true`` in the request.

        The following fields are available for findings:

        * ``external_id`` : The resource external ID related to the finding.
        * ``description`` : The description and remediation steps for the finding.
        * ``datadog_link`` : The Datadog relative link for the finding.
        * ``ip_addresses`` : The list of private IP addresses for the resource related to the finding.

        **Response**

        The response includes an array of finding objects, pagination metadata, and a count of items that match the query.

        Each finding object contains the following:

        * The finding ID that can be used in a ``GetFinding`` request to retrieve the full finding details.
        * Core attributes, including status, evaluation, high-level resource details, muted state, and rule details.
        * ``evaluation_changed_at`` and ``resource_discovery_date`` time stamps.
        * An array of associated tags.

        :param page_limit: Limit the number of findings returned. Must be <= 1000.
        :type page_limit: int, optional
        :param snapshot_timestamp: Return findings for a given snapshot of time (Unix ms).
        :type snapshot_timestamp: int, optional
        :param page_cursor: Return the next page of findings pointed to by the cursor.
        :type page_cursor: str, optional
        :param filter_tags: Return findings that have these associated tags (repeatable).
        :type filter_tags: str, optional
        :param filter_evaluation_changed_at: Return findings that have changed from pass to fail or vice versa on a specified date (Unix ms) or date range (using comparison operators).
        :type filter_evaluation_changed_at: str, optional
        :param filter_muted: Set to ``true`` to return findings that are muted. Set to ``false`` to return unmuted findings.
        :type filter_muted: bool, optional
        :param filter_rule_id: Return findings for the specified rule ID.
        :type filter_rule_id: str, optional
        :param filter_rule_name: Return findings for the specified rule.
        :type filter_rule_name: str, optional
        :param filter_resource_type: Return only findings for the specified resource type.
        :type filter_resource_type: str, optional
        :param filter_resource_id: Return only findings for the specified resource id.
        :type filter_resource_id: str, optional
        :param filter_discovery_timestamp: Return findings that were found on a specified date (Unix ms) or date range (using comparison operators).
        :type filter_discovery_timestamp: str, optional
        :param filter_evaluation: Return only ``pass`` or ``fail`` findings.
        :type filter_evaluation: FindingEvaluation, optional
        :param filter_status: Return only findings with the specified status.
        :type filter_status: FindingStatus, optional
        :param filter_vulnerability_type: Return findings that match the selected vulnerability types (repeatable).
        :type filter_vulnerability_type: [FindingVulnerabilityType], optional
        :param detailed_findings: Return additional fields for some findings.
        :type detailed_findings: bool, optional
        :rtype: ListFindingsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if snapshot_timestamp is not unset:
            kwargs["snapshot_timestamp"] = snapshot_timestamp

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_evaluation_changed_at is not unset:
            kwargs["filter_evaluation_changed_at"] = filter_evaluation_changed_at

        if filter_muted is not unset:
            kwargs["filter_muted"] = filter_muted

        if filter_rule_id is not unset:
            kwargs["filter_rule_id"] = filter_rule_id

        if filter_rule_name is not unset:
            kwargs["filter_rule_name"] = filter_rule_name

        if filter_resource_type is not unset:
            kwargs["filter_resource_type"] = filter_resource_type

        if filter_resource_id is not unset:
            kwargs["filter_resource_id"] = filter_resource_id

        if filter_discovery_timestamp is not unset:
            kwargs["filter_discovery_timestamp"] = filter_discovery_timestamp

        if filter_evaluation is not unset:
            kwargs["filter_evaluation"] = filter_evaluation

        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if filter_vulnerability_type is not unset:
            kwargs["filter_vulnerability_type"] = filter_vulnerability_type

        if detailed_findings is not unset:
            kwargs["detailed_findings"] = detailed_findings

        return self._list_findings_endpoint.call_with_http_info(**kwargs)

    def list_findings_with_pagination(
        self,
        *,
        page_limit: Union[int, UnsetType] = unset,
        snapshot_timestamp: Union[int, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        filter_tags: Union[str, UnsetType] = unset,
        filter_evaluation_changed_at: Union[str, UnsetType] = unset,
        filter_muted: Union[bool, UnsetType] = unset,
        filter_rule_id: Union[str, UnsetType] = unset,
        filter_rule_name: Union[str, UnsetType] = unset,
        filter_resource_type: Union[str, UnsetType] = unset,
        filter_resource_id: Union[str, UnsetType] = unset,
        filter_discovery_timestamp: Union[str, UnsetType] = unset,
        filter_evaluation: Union[FindingEvaluation, UnsetType] = unset,
        filter_status: Union[FindingStatus, UnsetType] = unset,
        filter_vulnerability_type: Union[List[FindingVulnerabilityType], UnsetType] = unset,
        detailed_findings: Union[bool, UnsetType] = unset,
    ) -> collections.abc.Iterable[Finding]:
        """List findings.

        Provide a paginated version of :meth:`list_findings`, returning all items.

        :param page_limit: Limit the number of findings returned. Must be <= 1000.
        :type page_limit: int, optional
        :param snapshot_timestamp: Return findings for a given snapshot of time (Unix ms).
        :type snapshot_timestamp: int, optional
        :param page_cursor: Return the next page of findings pointed to by the cursor.
        :type page_cursor: str, optional
        :param filter_tags: Return findings that have these associated tags (repeatable).
        :type filter_tags: str, optional
        :param filter_evaluation_changed_at: Return findings that have changed from pass to fail or vice versa on a specified date (Unix ms) or date range (using comparison operators).
        :type filter_evaluation_changed_at: str, optional
        :param filter_muted: Set to ``true`` to return findings that are muted. Set to ``false`` to return unmuted findings.
        :type filter_muted: bool, optional
        :param filter_rule_id: Return findings for the specified rule ID.
        :type filter_rule_id: str, optional
        :param filter_rule_name: Return findings for the specified rule.
        :type filter_rule_name: str, optional
        :param filter_resource_type: Return only findings for the specified resource type.
        :type filter_resource_type: str, optional
        :param filter_resource_id: Return only findings for the specified resource id.
        :type filter_resource_id: str, optional
        :param filter_discovery_timestamp: Return findings that were found on a specified date (Unix ms) or date range (using comparison operators).
        :type filter_discovery_timestamp: str, optional
        :param filter_evaluation: Return only ``pass`` or ``fail`` findings.
        :type filter_evaluation: FindingEvaluation, optional
        :param filter_status: Return only findings with the specified status.
        :type filter_status: FindingStatus, optional
        :param filter_vulnerability_type: Return findings that match the selected vulnerability types (repeatable).
        :type filter_vulnerability_type: [FindingVulnerabilityType], optional
        :param detailed_findings: Return additional fields for some findings.
        :type detailed_findings: bool, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[Finding]
        """
        kwargs: Dict[str, Any] = {}
        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if snapshot_timestamp is not unset:
            kwargs["snapshot_timestamp"] = snapshot_timestamp

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_evaluation_changed_at is not unset:
            kwargs["filter_evaluation_changed_at"] = filter_evaluation_changed_at

        if filter_muted is not unset:
            kwargs["filter_muted"] = filter_muted

        if filter_rule_id is not unset:
            kwargs["filter_rule_id"] = filter_rule_id

        if filter_rule_name is not unset:
            kwargs["filter_rule_name"] = filter_rule_name

        if filter_resource_type is not unset:
            kwargs["filter_resource_type"] = filter_resource_type

        if filter_resource_id is not unset:
            kwargs["filter_resource_id"] = filter_resource_id

        if filter_discovery_timestamp is not unset:
            kwargs["filter_discovery_timestamp"] = filter_discovery_timestamp

        if filter_evaluation is not unset:
            kwargs["filter_evaluation"] = filter_evaluation

        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if filter_vulnerability_type is not unset:
            kwargs["filter_vulnerability_type"] = filter_vulnerability_type

        if detailed_findings is not unset:
            kwargs["detailed_findings"] = detailed_findings

        local_page_size = get_attribute_from_path(kwargs, "page_limit", 100)
        endpoint = self._list_findings_endpoint
        set_attribute_from_path(kwargs, "page_limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "page_cursor",
            "cursor_path": "meta.page.cursor",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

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

    def list_multiple_rulesets(
        self,
        body: GetMultipleRulesetsRequest,
    ) -> GetMultipleRulesetsResponse:
        """Ruleset get multiple.

        Get rules for multiple rulesets in batch.

        :type body: GetMultipleRulesetsRequest
        :rtype: GetMultipleRulesetsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._list_multiple_rulesets_endpoint.call_with_http_info(**kwargs)

    def list_muted_indicators(
        self,
        *,
        limit: Union[int, UnsetType] = unset,
        offset: Union[int, UnsetType] = unset,
        query: Union[str, UnsetType] = unset,
        sort: Union[MutedIndicatorSortField, UnsetType] = unset,
        order: Union[MutedIndicatorSortOrder, UnsetType] = unset,
    ) -> MutedIndicatorsListResponse:
        """List muted indicators.

        Get the known-good indicators that are muted for the organization, combining
        the global known-good list maintained by Datadog with indicators muted by the
        organization. Each indicator appears once.

        :param limit: Number of results per page. Values outside 1 to 500 fall back to the default.
        :type limit: int, optional
        :param offset: Pagination offset.
        :type offset: int, optional
        :param query: Search query supporting the facets ``indicator`` , ``indicator_type`` , ``source`` , ``reason`` , and ``scope``
            ( ``global`` or ``org`` ), with wildcards. Bare terms match against the indicator. ``scope:all`` is not a
            valid filter and matches nothing; use ``scope:global AND scope:org`` for indicators muted both
            globally and by the organization.
        :type query: str, optional
        :param sort: Field to sort by. When omitted, results are ordered by global popularity rank, then indicator.
        :type sort: MutedIndicatorSortField, optional
        :param order: Sort direction.
        :type order: MutedIndicatorSortOrder, optional
        :rtype: MutedIndicatorsListResponse
        """
        kwargs: Dict[str, Any] = {}
        if limit is not unset:
            kwargs["limit"] = limit

        if offset is not unset:
            kwargs["offset"] = offset

        if query is not unset:
            kwargs["query"] = query

        if sort is not unset:
            kwargs["sort"] = sort

        if order is not unset:
            kwargs["order"] = order

        return self._list_muted_indicators_endpoint.call_with_http_info(**kwargs)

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

    def list_scanned_assets_metadata(
        self,
        *,
        page_token: Union[str, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_asset_type: Union[CloudAssetType, UnsetType] = unset,
        filter_asset_name: Union[str, UnsetType] = unset,
        filter_last_success_origin: Union[str, UnsetType] = unset,
        filter_last_success_env: Union[str, UnsetType] = unset,
    ) -> ScannedAssetsMetadata:
        """List scanned assets metadata.

        Get a list of security scanned assets metadata for an organization.

        **Pagination**

        For the "List Vulnerabilities" endpoint, see the `Pagination section <#pagination>`_.

        **Filtering**

        For the "List Vulnerabilities" endpoint, see the `Filtering section <#filtering>`_.

        **Metadata**

         For the "List Vulnerabilities" endpoint, see the `Metadata section <#metadata>`_.

        **Related endpoints**

        This endpoint returns additional metadata for cloud resources that is not available from the standard resource endpoints. To access a richer dataset, call this endpoint together with the relevant resource endpoint(s) and merge (join) their results using the resource identifier.

        **Hosts**

        To enrich host data, join the response from the `Hosts <https://docs.datadoghq.com/api/latest/hosts/>`_ endpoint with the response from the scanned-assets-metadata endpoint on the following key fields:

        .. list-table::
           :header-rows: 1

           * - ENDPOINT
             - JOIN KEY
             - TYPE
           * - `/api/v1/hosts <https://docs.datadoghq.com/api/latest/hosts/>`_
             - host_list.host_name
             - string
           * - /api/v2/security/scanned-assets-metadata
             - data.attributes.asset.name
             - string

        **Host Images**

        To enrich host image data, join the response from the `Hosts <https://docs.datadoghq.com/api/latest/hosts/>`_ endpoint with the response from the scanned-assets-metadata endpoint on the following key fields:

        .. list-table::
           :header-rows: 1

           * - ENDPOINT
             - JOIN KEY
             - TYPE
           * - `/api/v1/hosts <https://docs.datadoghq.com/api/latest/hosts/>`_
             - host_list.tags_by_source["Amazon Web Services"]["image"]
             - string
           * - /api/v2/security/scanned-assets-metadata
             - data.attributes.asset.name
             - string

        **Container Images**

        To enrich container image data, join the response from the `Container Images <https://docs.datadoghq.com/api/latest/container-images/>`_ endpoint with the response from the scanned-assets-metadata endpoint on the following key fields:

        .. list-table::
           :header-rows: 1

           * - ENDPOINT
             - JOIN KEY
             - TYPE
           * - `/api/v2/container_images <https://docs.datadoghq.com/api/latest/container-images/>`_
             - ``data.attributes.name`` @ ``data.attributes.repo_digest``
             - string
           * - /api/v2/security/scanned-assets-metadata
             - data.attributes.asset.name
             - string


        :param page_token: Its value must come from the ``links`` section of the response of the first request. Do not manually edit it.
        :type page_token: str, optional
        :param page_number: The page number to be retrieved. It should be equal to or greater than 1.
        :type page_number: int, optional
        :param filter_asset_type: The type of the scanned asset.
        :type filter_asset_type: CloudAssetType, optional
        :param filter_asset_name: The name of the scanned asset.
        :type filter_asset_name: str, optional
        :param filter_last_success_origin: The origin of last success scan.
        :type filter_last_success_origin: str, optional
        :param filter_last_success_env: The environment of last success scan.
        :type filter_last_success_env: str, optional
        :rtype: ScannedAssetsMetadata
        """
        kwargs: Dict[str, Any] = {}
        if page_token is not unset:
            kwargs["page_token"] = page_token

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_asset_type is not unset:
            kwargs["filter_asset_type"] = filter_asset_type

        if filter_asset_name is not unset:
            kwargs["filter_asset_name"] = filter_asset_name

        if filter_last_success_origin is not unset:
            kwargs["filter_last_success_origin"] = filter_last_success_origin

        if filter_last_success_env is not unset:
            kwargs["filter_last_success_env"] = filter_last_success_env

        return self._list_scanned_assets_metadata_endpoint.call_with_http_info(**kwargs)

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

    def list_security_findings(
        self,
        *,
        filter_query: Union[str, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        sort: Union[SecurityFindingsSort, UnsetType] = unset,
    ) -> ListSecurityFindingsResponse:
        """List security findings.

        Get a list of security findings that match a search query. `See the schema for security findings <https://docs.datadoghq.com/security/guide/findings-schema/>`_.

        This endpoint takes the query, sort, and pagination as URL query parameters. ``SearchSecurityFindings`` ( ``POST /api/v2/security/findings/search`` ) accepts the same parameters in a JSON request body and returns the same results, so pick by how you want to send them. Use this endpoint when the query fits easily in a URL. To send the query in a JSON body without URL encoding, use ``SearchSecurityFindings`` instead. A ``meta.page.after`` cursor from either endpoint works on the other.

        Use this endpoint rather than ``ListFindings`` ( ``GET /api/v2/posture_management/findings`` ), which uses the legacy security findings data model and is planned for deprecation.

        **Query Syntax**

        This endpoint uses the logs query syntax. Findings attributes (living in the attributes.attributes. namespace) are prefixed by @ when queried. Tags are queried without a prefix.

        Example: ``@severity:(critical OR high) @status:open team:platform``

        :param filter_query: The search query following log search syntax.
        :type filter_query: str, optional
        :param page_cursor: Get the next page of results with a cursor provided in the previous query.
        :type page_cursor: str, optional
        :param page_limit: The maximum number of findings in the response.
        :type page_limit: int, optional
        :param sort: Sorts by @detection_changed_at.
        :type sort: SecurityFindingsSort, optional
        :rtype: ListSecurityFindingsResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if sort is not unset:
            kwargs["sort"] = sort

        return self._list_security_findings_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_with_pagination(
        self,
        *,
        filter_query: Union[str, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        sort: Union[SecurityFindingsSort, UnsetType] = unset,
    ) -> collections.abc.Iterable[SecurityFindingsData]:
        """List security findings.

        Provide a paginated version of :meth:`list_security_findings`, returning all items.

        :param filter_query: The search query following log search syntax.
        :type filter_query: str, optional
        :param page_cursor: Get the next page of results with a cursor provided in the previous query.
        :type page_cursor: str, optional
        :param page_limit: The maximum number of findings in the response.
        :type page_limit: int, optional
        :param sort: Sorts by @detection_changed_at.
        :type sort: SecurityFindingsSort, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[SecurityFindingsData]
        """
        kwargs: Dict[str, Any] = {}
        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if sort is not unset:
            kwargs["sort"] = sort

        local_page_size = get_attribute_from_path(kwargs, "page_limit", 10)
        endpoint = self._list_security_findings_endpoint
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

    def list_security_findings_automation_default_inbox_rules(
        self,
    ) -> DefaultInboxRulesResponse:
        """Get all default inbox rules.

        Get all default inbox rules for the current organization.
        Datadog manages default inbox rules. Their name, rule, and action are
        read-only, and each organization can change only whether they are enabled.

        :rtype: DefaultInboxRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_security_findings_automation_default_inbox_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_automation_due_date_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> DueDateRulesResponse:
        """Get all due date rules.

        Get all due date rules for the current organization.
        A due date rule sets a remediation due date on the findings that match its ``rule`` : a number of
        days per severity, counted from ``action.due_from`` (when the finding was first seen, or when a
        fix became available).
        The response lists rules in evaluation order: Datadog checks each finding against the due date
        rules in this order and applies the first one that matches. A rule only matches findings whose
        severity is listed in its ``action.due_days_per_severity``. To change the order, use
        ``ReorderSecurityFindingsAutomationDueDateRules``.

        :param page_size: The number of rules per page. Maximum is 1,000.
        :type page_size: int, optional
        :param page_number: The page number to return, starting at 0.
        :type page_number: int, optional
        :rtype: DueDateRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_findings_automation_due_date_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_automation_inbox_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> InboxRulesResponse:
        """Get all inbox rules.

        Get all inbox rules for the current organization.
        An inbox rule adds the findings that match its ``rule`` to the Security Inbox. This list
        doesn't include the default inbox rules that Datadog manages. To get those, use
        ``ListSecurityFindingsAutomationDefaultInboxRules``.
        The response lists rules in evaluation order: Datadog checks each finding against the inbox
        rules in this order and applies the first one that matches. Datadog checks the default inbox rules
        before these rules. To change the order, use ``ReorderSecurityFindingsAutomationInboxRules``.

        :param page_size: The number of rules per page. Maximum is 1,000.
        :type page_size: int, optional
        :param page_number: The page number to return, starting at 0.
        :type page_number: int, optional
        :rtype: InboxRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_findings_automation_inbox_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_automation_mute_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> MuteRulesResponse:
        """Get all mute rules.

        Get all mute rules for the current organization.
        A mute rule automatically mutes new and existing findings that match its ``rule`` (finding types and query),
        using the reason in its ``action``. To mute or unmute specific findings by ID as a one-time action,
        use ``MuteSecurityFindings`` instead.
        The response lists rules in evaluation order: Datadog checks each finding against the mute
        rules in this order and applies the first one that matches. To change the order, use
        ``ReorderSecurityFindingsAutomationMuteRules``.

        :param page_size: The number of rules per page. Maximum is 1,000.
        :type page_size: int, optional
        :param page_number: The page number to return, starting at 0.
        :type page_number: int, optional
        :rtype: MuteRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_findings_automation_mute_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_automation_severity_modifier_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> SeverityModifierRulesResponse:
        """Get all severity modifier rules.

        Get all severity modifier rules for the current organization.
        A severity modifier rule changes the severity of the findings that match its ``rule`` : it either
        sets a fixed severity or shifts it up or down by one rank. Severity modifier rules run before
        mute, due date, inbox, and ticket creation rules, so those rules see the modified severity.
        To override the severity of specific findings by ID, use ``UpdateFindingsSeverity`` instead.
        The response lists rules in evaluation order: Datadog checks each finding against the severity modifier
        rules in this order and applies the first one that would change the severity of the finding.
        To change the order, use
        ``ReorderSecurityFindingsAutomationSeverityModifierRules``.

        :param page_size: The number of rules per page. Maximum is 1,000.
        :type page_size: int, optional
        :param page_number: The page number to return, starting at 0.
        :type page_number: int, optional
        :rtype: SeverityModifierRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_findings_automation_severity_modifier_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_automation_ticket_creation_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> TicketCreationRulesResponse:
        """Get all ticket creation rules.

        Get all ticket creation rules for the current organization.
        A ticket creation rule automatically creates tickets for new findings that match its ``rule`` ,
        in Jira, Linear, or Datadog Work Management ( ``action.target`` ; formerly Case Management), up to
        ``action.max_tickets_per_day``.
        Each returned rule includes its scope ( ``rule`` ), its target project, assignee, and ticket
        fields ( ``action`` ), and ``action.auto_disabled_reason`` when Datadog disabled the rule after a
        ticketing integration error.
        The response lists rules in evaluation order: Datadog checks each finding against the ticket creation
        rules in this order and applies the first one that matches. To change the order, use
        ``ReorderSecurityFindingsAutomationTicketCreationRules``.

        :param page_size: The number of rules per page. Maximum is 1,000.
        :type page_size: int, optional
        :param page_number: The page number to return, starting at 0.
        :type page_number: int, optional
        :rtype: TicketCreationRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_findings_automation_ticket_creation_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_notification_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> FindingNotificationRuleListResponse:
        """Get all findings notification rules.

        Returns the list of notification rules for security findings. Invalid ``page[number]`` or ``page[size]`` values return a 400.

        :param page_size: The number of notification rules per page. Maximum is 1000.
        :type page_size: int, optional
        :param page_number: The page number to return, starting at 0.
        :type page_number: int, optional
        :rtype: FindingNotificationRuleListResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_findings_notification_rules_endpoint.call_with_http_info(**kwargs)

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

    def list_security_monitoring_rule_health(
        self,
        *,
        status: Union[SecurityMonitoringRuleHealthStatus, UnsetType] = unset,
    ) -> SecurityMonitoringRuleHealthListResponse:
        """List rule health.

        List the health status of your organization's Cloud SIEM detection rules. The status
        reflects any ``MUTED`` or ``ACK`` hygiene action recorded on the rule.

        :param status: Filter rules by health status, case-insensitive. Filters on the status returned in the
            response, after any ``MUTED`` or ``ACK`` override.
        :type status: SecurityMonitoringRuleHealthStatus, optional
        :rtype: SecurityMonitoringRuleHealthListResponse
        """
        kwargs: Dict[str, Any] = {}
        if status is not unset:
            kwargs["status"] = status

        return self._list_security_monitoring_rule_health_endpoint.call_with_http_info(**kwargs)

    def list_security_monitoring_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        query: Union[str, UnsetType] = unset,
        sort: Union[SecurityMonitoringRuleSort, UnsetType] = unset,
    ) -> SecurityMonitoringListRulesResponse:
        """List rules.

        List the organization's detection rules, default and custom, for the rule types of the
        security products enabled in the organization:

        * Cloud SIEM: ``log_detection`` and ``signal_correlation``
        * Cloud Security: ``cloud_configuration`` and ``infrastructure_configuration``
        * Workload Protection: ``workload_security``
        * App and API Protection, which includes AI Guard rules: ``application_security`` and
          ``api_security``

        Filter with ``query`` , for example ``type:application_security ai_guard_rule:true`` for AI
        Guard detection rules, ``source:cloudtrail enabled:true`` , or ``defaultRule:false`` for
        custom rules. Use a rule's ``id`` with ``GetSecurityMonitoringRule`` for its full
        definition. Results are paged with ``page[size]`` and ``page[number]``.

        :param page_size: Number of items to return per page. The maximum allowed value is 100.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :param query: A search query to filter security rules. Free text matches the rule name. ``key:value``
            terms filter on attributes such as ``type`` , ``source`` , ``severity`` , ``enabled`` , and
            ``defaultRule`` , or on a rule tag written as is, such as ``ai_guard_rule:true``. Combine
            terms with spaces.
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

    def list_signal_grouping_strategies(
        self,
        *,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        filter_name: Union[str, UnsetType] = unset,
        filter_strategy_type: Union[SignalGroupingStrategyType, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        filter_id: Union[str, UnsetType] = unset,
        filter_updated_at_from: Union[datetime, UnsetType] = unset,
        filter_updated_at_to: Union[datetime, UnsetType] = unset,
        sort: Union[SignalGroupingStrategySort, UnsetType] = unset,
    ) -> SignalGroupingStrategyListResponse:
        """List signal grouping strategies.

        List the signal grouping strategies of the organization, both system and user-defined. Results are paginated and can be filtered and sorted.

        :param page_number: Zero-indexed page to return. Defaults to 0.
        :type page_number: int, optional
        :param page_size: Strategies per page. Defaults to 25 and cannot exceed 100.
        :type page_size: int, optional
        :param filter_name: Case-insensitive substring to match against the strategy name.
        :type filter_name: str, optional
        :param filter_strategy_type: Return only strategies of this type.
        :type filter_strategy_type: SignalGroupingStrategyType, optional
        :param filter_query: Case-insensitive substring to match against the strategy name or description.
        :type filter_query: str, optional
        :param filter_id: Comma-separated strategy identifiers, up to 100. Sending more than 100 identifiers returns a 400 ``invalid_field`` error.
        :type filter_id: str, optional
        :param filter_updated_at_from: Return only strategies updated at or after this time, in RFC 3339 format.
        :type filter_updated_at_from: datetime, optional
        :param filter_updated_at_to: Return only strategies updated at or before this time, in RFC 3339 format. This time must not be earlier than ``filter[updated_at][from]``.
        :type filter_updated_at_to: datetime, optional
        :param sort: Field and direction used to sort strategies. A leading hyphen sorts in descending order.
        :type sort: SignalGroupingStrategySort, optional
        :rtype: SignalGroupingStrategyListResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if filter_name is not unset:
            kwargs["filter_name"] = filter_name

        if filter_strategy_type is not unset:
            kwargs["filter_strategy_type"] = filter_strategy_type

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_id is not unset:
            kwargs["filter_id"] = filter_id

        if filter_updated_at_from is not unset:
            kwargs["filter_updated_at_from"] = filter_updated_at_from

        if filter_updated_at_to is not unset:
            kwargs["filter_updated_at_to"] = filter_updated_at_to

        if sort is not unset:
            kwargs["sort"] = sort

        return self._list_signal_grouping_strategies_endpoint.call_with_http_info(**kwargs)

    def list_static_analysis_codegen_rulesets(
        self,
    ) -> SastRulesetsResponse:
        """List codegen rulesets.

        Get the rulesets relevant for code generation for the authenticated user.

        :rtype: SastRulesetsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_static_analysis_codegen_rulesets_endpoint.call_with_http_info(**kwargs)

    def list_vulnerabilities(
        self,
        *,
        page_token: Union[str, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_type: Union[VulnerabilityType, UnsetType] = unset,
        filter_cvss_base_score_op: Union[float, UnsetType] = unset,
        filter_cvss_base_severity: Union[VulnerabilitySeverity, UnsetType] = unset,
        filter_cvss_base_vector: Union[str, UnsetType] = unset,
        filter_cvss_datadog_score_op: Union[float, UnsetType] = unset,
        filter_cvss_datadog_severity: Union[VulnerabilitySeverity, UnsetType] = unset,
        filter_cvss_datadog_vector: Union[str, UnsetType] = unset,
        filter_status: Union[VulnerabilityStatus, UnsetType] = unset,
        filter_tool: Union[VulnerabilityTool, UnsetType] = unset,
        filter_library_name: Union[str, UnsetType] = unset,
        filter_library_version: Union[str, UnsetType] = unset,
        filter_advisory_id: Union[str, UnsetType] = unset,
        filter_risks_exploitation_probability: Union[bool, UnsetType] = unset,
        filter_risks_poc_exploit_available: Union[bool, UnsetType] = unset,
        filter_risks_exploit_available: Union[bool, UnsetType] = unset,
        filter_risks_epss_score_op: Union[float, UnsetType] = unset,
        filter_risks_epss_severity: Union[VulnerabilitySeverity, UnsetType] = unset,
        filter_language: Union[str, UnsetType] = unset,
        filter_ecosystem: Union[VulnerabilityEcosystem, UnsetType] = unset,
        filter_code_location_location: Union[str, UnsetType] = unset,
        filter_code_location_file_path: Union[str, UnsetType] = unset,
        filter_code_location_method: Union[str, UnsetType] = unset,
        filter_fix_available: Union[bool, UnsetType] = unset,
        filter_repo_digests: Union[str, UnsetType] = unset,
        filter_origin: Union[str, UnsetType] = unset,
        filter_running_kernel: Union[bool, UnsetType] = unset,
        filter_asset_name: Union[str, UnsetType] = unset,
        filter_asset_type: Union[AssetType, UnsetType] = unset,
        filter_asset_version_first: Union[str, UnsetType] = unset,
        filter_asset_version_last: Union[str, UnsetType] = unset,
        filter_asset_repository_url: Union[str, UnsetType] = unset,
        filter_asset_risks_in_production: Union[bool, UnsetType] = unset,
        filter_asset_risks_under_attack: Union[bool, UnsetType] = unset,
        filter_asset_risks_is_publicly_accessible: Union[bool, UnsetType] = unset,
        filter_asset_risks_has_privileged_access: Union[bool, UnsetType] = unset,
        filter_asset_risks_has_access_to_sensitive_data: Union[bool, UnsetType] = unset,
        filter_asset_environments: Union[str, UnsetType] = unset,
        filter_asset_teams: Union[str, UnsetType] = unset,
        filter_asset_arch: Union[str, UnsetType] = unset,
        filter_asset_operating_system_name: Union[str, UnsetType] = unset,
        filter_asset_operating_system_version: Union[str, UnsetType] = unset,
    ) -> ListVulnerabilitiesResponse:
        """List vulnerabilities. **Deprecated**.

        Get a list of vulnerabilities.

        **Pagination**

        Pagination is enabled by default in both ``vulnerabilities`` and ``assets``. The size of the page varies depending on the endpoint and cannot be modified. To automate the request of the next page, you can use the links section in the response.

        This endpoint will return paginated responses. The pages are stored in the links section of the response:

        .. code-block:: JSON

           {
             "data": [...],
             "meta": {...},
             "links": {
               "self": "https://.../api/v2/security/vulnerabilities",
               "first": "https://.../api/v2/security/vulnerabilities?page[number]=1&page[token]=abc",
               "last": "https://.../api/v2/security/vulnerabilities?page[number]=43&page[token]=abc",
               "next": "https://.../api/v2/security/vulnerabilities?page[number]=2&page[token]=abc"
             }
           }

        * ``links.previous`` is empty if the first page is requested.
        * ``links.next`` is empty if the last page is requested.

        **Token**

        Vulnerabilities can be created, updated or deleted at any point in time.

        Upon the first request, a token is created to ensure consistency across subsequent paginated requests.

        A token is valid only for 24 hours.

        **First request**

        We consider a request to be the first request when there is no ``page[token]`` parameter.

        The response of this first request contains the newly created token in the ``links`` section.

        This token can then be used in the subsequent paginated requests.

        *Note: The first request may take longer to complete than subsequent requests.*

        **Subsequent requests**

        Any request containing valid ``page[token]`` and ``page[number]`` parameters will be considered a subsequent request.

        If the ``token`` is invalid, a ``404`` response will be returned.

        If the page ``number`` is invalid, a ``400`` response will be returned.

        The returned ``token`` is valid for all requests in the pagination sequence. To send paginated requests in parallel, reuse the same ``token`` and change only the ``page[number]`` parameter.

        **Filtering**

        The request can include some filter parameters to filter the data to be retrieved. The format of the filter parameters follows the `JSON:API format <https://jsonapi.org/format/#fetching-filtering>`_ : ``filter[$prop_name]`` , where ``prop_name`` is the property name in the entity being filtered by.

        All filters can include multiple values, where data will be filtered with an OR clause: ``filter[title]=Title1,Title2`` will filter all vulnerabilities where title is equal to ``Title1`` OR ``Title2``.

        String filters are case sensitive.

        Boolean filters accept ``true`` or ``false`` as values.

        Number filters must include an operator as a second filter input: ``filter[$prop_name][$operator]``. For example, for the vulnerabilities endpoint: ``filter[cvss.base.score][lte]=8``.

        Available operators are: ``eq`` (==), ``lt`` (<), ``lte`` (<=), ``gt`` (>) and ``gte`` (>=).

        **Metadata**

        Following `JSON:API format <https://jsonapi.org/format/#document-meta>`_ , object including non-standard meta-information.

        This endpoint includes the meta member in the response. For more details on each of the properties included in this section, check the endpoints response tables.

        .. code-block:: JSON

           {
             "data": [...],
             "meta": {
               "total": 1500,
               "count": 18732,
               "token": "some_token"
             },
             "links": {...}
           }

        **Extensions**

        Requests may include extensions to modify the behavior of the requested endpoint. The filter parameters follow the `JSON:API format <https://jsonapi.org/extensions/#extensions>`_ format: ``ext:$extension_name`` , where ``extension_name`` is the name of the modifier that is being applied.

        Extensions can only include one value: ``ext:modifier=value``.

        :param page_token: Its value must come from the ``links`` section of the response of the first request. Do not manually edit it.
        :type page_token: str, optional
        :param page_number: The page number to be retrieved. It should be equal or greater than ``1``
        :type page_number: int, optional
        :param filter_type: Filter by vulnerability type.
        :type filter_type: VulnerabilityType, optional
        :param filter_cvss_base_score_op: Filter by vulnerability base (i.e. from the original advisory) severity score.
        :type filter_cvss_base_score_op: float, optional
        :param filter_cvss_base_severity: Filter by vulnerability base severity.
        :type filter_cvss_base_severity: VulnerabilitySeverity, optional
        :param filter_cvss_base_vector: Filter by vulnerability base CVSS vector.
        :type filter_cvss_base_vector: str, optional
        :param filter_cvss_datadog_score_op: Filter by vulnerability Datadog severity score.
        :type filter_cvss_datadog_score_op: float, optional
        :param filter_cvss_datadog_severity: Filter by vulnerability Datadog severity.
        :type filter_cvss_datadog_severity: VulnerabilitySeverity, optional
        :param filter_cvss_datadog_vector: Filter by vulnerability Datadog CVSS vector.
        :type filter_cvss_datadog_vector: str, optional
        :param filter_status: Filter by the status of the vulnerability.
        :type filter_status: VulnerabilityStatus, optional
        :param filter_tool: Filter by the tool of the vulnerability.
        :type filter_tool: VulnerabilityTool, optional
        :param filter_library_name: Filter by library name.
        :type filter_library_name: str, optional
        :param filter_library_version: Filter by library version.
        :type filter_library_version: str, optional
        :param filter_advisory_id: Filter by advisory ID.
        :type filter_advisory_id: str, optional
        :param filter_risks_exploitation_probability: Filter by exploitation probability.
        :type filter_risks_exploitation_probability: bool, optional
        :param filter_risks_poc_exploit_available: Filter by POC exploit availability.
        :type filter_risks_poc_exploit_available: bool, optional
        :param filter_risks_exploit_available: Filter by public exploit availability.
        :type filter_risks_exploit_available: bool, optional
        :param filter_risks_epss_score_op: Filter by vulnerability `EPSS <https://www.first.org/epss/>`_ severity score.
        :type filter_risks_epss_score_op: float, optional
        :param filter_risks_epss_severity: Filter by vulnerability `EPSS <https://www.first.org/epss/>`_ severity.
        :type filter_risks_epss_severity: VulnerabilitySeverity, optional
        :param filter_language: Filter by language.
        :type filter_language: str, optional
        :param filter_ecosystem: Filter by ecosystem.
        :type filter_ecosystem: VulnerabilityEcosystem, optional
        :param filter_code_location_location: Filter by vulnerability location.
        :type filter_code_location_location: str, optional
        :param filter_code_location_file_path: Filter by vulnerability file path.
        :type filter_code_location_file_path: str, optional
        :param filter_code_location_method: Filter by method.
        :type filter_code_location_method: str, optional
        :param filter_fix_available: Filter by fix availability.
        :type filter_fix_available: bool, optional
        :param filter_repo_digests: Filter by vulnerability ``repo_digest`` (when the vulnerability is related to ``Image`` asset).
        :type filter_repo_digests: str, optional
        :param filter_origin: Filter by origin.
        :type filter_origin: str, optional
        :param filter_running_kernel: Filter for whether the vulnerability affects a running kernel (for vulnerabilities related to a ``Host`` asset).
        :type filter_running_kernel: bool, optional
        :param filter_asset_name: Filter by asset name. This field supports the usage of wildcards (*).
        :type filter_asset_name: str, optional
        :param filter_asset_type: Filter by asset type.
        :type filter_asset_type: AssetType, optional
        :param filter_asset_version_first: Filter by the first version of the asset this vulnerability has been detected on.
        :type filter_asset_version_first: str, optional
        :param filter_asset_version_last: Filter by the last version of the asset this vulnerability has been detected on.
        :type filter_asset_version_last: str, optional
        :param filter_asset_repository_url: Filter by the repository url associated to the asset.
        :type filter_asset_repository_url: str, optional
        :param filter_asset_risks_in_production: Filter whether the asset is in production or not.
        :type filter_asset_risks_in_production: bool, optional
        :param filter_asset_risks_under_attack: Filter whether the asset is under attack or not.
        :type filter_asset_risks_under_attack: bool, optional
        :param filter_asset_risks_is_publicly_accessible: Filter whether the asset is publicly accessible or not.
        :type filter_asset_risks_is_publicly_accessible: bool, optional
        :param filter_asset_risks_has_privileged_access: Filter whether the asset is publicly accessible or not.
        :type filter_asset_risks_has_privileged_access: bool, optional
        :param filter_asset_risks_has_access_to_sensitive_data: Filter whether the asset  has access to sensitive data or not.
        :type filter_asset_risks_has_access_to_sensitive_data: bool, optional
        :param filter_asset_environments: Filter by asset environments.
        :type filter_asset_environments: str, optional
        :param filter_asset_teams: Filter by asset teams.
        :type filter_asset_teams: str, optional
        :param filter_asset_arch: Filter by asset architecture.
        :type filter_asset_arch: str, optional
        :param filter_asset_operating_system_name: Filter by asset operating system name.
        :type filter_asset_operating_system_name: str, optional
        :param filter_asset_operating_system_version: Filter by asset operating system version.
        :type filter_asset_operating_system_version: str, optional
        :rtype: ListVulnerabilitiesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_token is not unset:
            kwargs["page_token"] = page_token

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_type is not unset:
            kwargs["filter_type"] = filter_type

        if filter_cvss_base_score_op is not unset:
            kwargs["filter_cvss_base_score_op"] = filter_cvss_base_score_op

        if filter_cvss_base_severity is not unset:
            kwargs["filter_cvss_base_severity"] = filter_cvss_base_severity

        if filter_cvss_base_vector is not unset:
            kwargs["filter_cvss_base_vector"] = filter_cvss_base_vector

        if filter_cvss_datadog_score_op is not unset:
            kwargs["filter_cvss_datadog_score_op"] = filter_cvss_datadog_score_op

        if filter_cvss_datadog_severity is not unset:
            kwargs["filter_cvss_datadog_severity"] = filter_cvss_datadog_severity

        if filter_cvss_datadog_vector is not unset:
            kwargs["filter_cvss_datadog_vector"] = filter_cvss_datadog_vector

        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if filter_tool is not unset:
            kwargs["filter_tool"] = filter_tool

        if filter_library_name is not unset:
            kwargs["filter_library_name"] = filter_library_name

        if filter_library_version is not unset:
            kwargs["filter_library_version"] = filter_library_version

        if filter_advisory_id is not unset:
            kwargs["filter_advisory_id"] = filter_advisory_id

        if filter_risks_exploitation_probability is not unset:
            kwargs["filter_risks_exploitation_probability"] = filter_risks_exploitation_probability

        if filter_risks_poc_exploit_available is not unset:
            kwargs["filter_risks_poc_exploit_available"] = filter_risks_poc_exploit_available

        if filter_risks_exploit_available is not unset:
            kwargs["filter_risks_exploit_available"] = filter_risks_exploit_available

        if filter_risks_epss_score_op is not unset:
            kwargs["filter_risks_epss_score_op"] = filter_risks_epss_score_op

        if filter_risks_epss_severity is not unset:
            kwargs["filter_risks_epss_severity"] = filter_risks_epss_severity

        if filter_language is not unset:
            kwargs["filter_language"] = filter_language

        if filter_ecosystem is not unset:
            kwargs["filter_ecosystem"] = filter_ecosystem

        if filter_code_location_location is not unset:
            kwargs["filter_code_location_location"] = filter_code_location_location

        if filter_code_location_file_path is not unset:
            kwargs["filter_code_location_file_path"] = filter_code_location_file_path

        if filter_code_location_method is not unset:
            kwargs["filter_code_location_method"] = filter_code_location_method

        if filter_fix_available is not unset:
            kwargs["filter_fix_available"] = filter_fix_available

        if filter_repo_digests is not unset:
            kwargs["filter_repo_digests"] = filter_repo_digests

        if filter_origin is not unset:
            kwargs["filter_origin"] = filter_origin

        if filter_running_kernel is not unset:
            kwargs["filter_running_kernel"] = filter_running_kernel

        if filter_asset_name is not unset:
            kwargs["filter_asset_name"] = filter_asset_name

        if filter_asset_type is not unset:
            kwargs["filter_asset_type"] = filter_asset_type

        if filter_asset_version_first is not unset:
            kwargs["filter_asset_version_first"] = filter_asset_version_first

        if filter_asset_version_last is not unset:
            kwargs["filter_asset_version_last"] = filter_asset_version_last

        if filter_asset_repository_url is not unset:
            kwargs["filter_asset_repository_url"] = filter_asset_repository_url

        if filter_asset_risks_in_production is not unset:
            kwargs["filter_asset_risks_in_production"] = filter_asset_risks_in_production

        if filter_asset_risks_under_attack is not unset:
            kwargs["filter_asset_risks_under_attack"] = filter_asset_risks_under_attack

        if filter_asset_risks_is_publicly_accessible is not unset:
            kwargs["filter_asset_risks_is_publicly_accessible"] = filter_asset_risks_is_publicly_accessible

        if filter_asset_risks_has_privileged_access is not unset:
            kwargs["filter_asset_risks_has_privileged_access"] = filter_asset_risks_has_privileged_access

        if filter_asset_risks_has_access_to_sensitive_data is not unset:
            kwargs["filter_asset_risks_has_access_to_sensitive_data"] = filter_asset_risks_has_access_to_sensitive_data

        if filter_asset_environments is not unset:
            kwargs["filter_asset_environments"] = filter_asset_environments

        if filter_asset_teams is not unset:
            kwargs["filter_asset_teams"] = filter_asset_teams

        if filter_asset_arch is not unset:
            kwargs["filter_asset_arch"] = filter_asset_arch

        if filter_asset_operating_system_name is not unset:
            kwargs["filter_asset_operating_system_name"] = filter_asset_operating_system_name

        if filter_asset_operating_system_version is not unset:
            kwargs["filter_asset_operating_system_version"] = filter_asset_operating_system_version

        warnings.warn("list_vulnerabilities is deprecated", DeprecationWarning, stacklevel=2)
        return self._list_vulnerabilities_endpoint.call_with_http_info(**kwargs)

    def list_vulnerable_assets(
        self,
        *,
        page_token: Union[str, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_name: Union[str, UnsetType] = unset,
        filter_type: Union[AssetType, UnsetType] = unset,
        filter_version_first: Union[str, UnsetType] = unset,
        filter_version_last: Union[str, UnsetType] = unset,
        filter_repository_url: Union[str, UnsetType] = unset,
        filter_risks_in_production: Union[bool, UnsetType] = unset,
        filter_risks_under_attack: Union[bool, UnsetType] = unset,
        filter_risks_is_publicly_accessible: Union[bool, UnsetType] = unset,
        filter_risks_has_privileged_access: Union[bool, UnsetType] = unset,
        filter_risks_has_access_to_sensitive_data: Union[bool, UnsetType] = unset,
        filter_environments: Union[str, UnsetType] = unset,
        filter_teams: Union[str, UnsetType] = unset,
        filter_arch: Union[str, UnsetType] = unset,
        filter_operating_system_name: Union[str, UnsetType] = unset,
        filter_operating_system_version: Union[str, UnsetType] = unset,
    ) -> ListVulnerableAssetsResponse:
        """List vulnerable assets.

        Get a list of vulnerable assets.

        **Pagination**

        Please review the `Pagination section for the "List Vulnerabilities" <#pagination>`_ endpoint.

        **Filtering**

        Please review the `Filtering section for the "List Vulnerabilities" <#filtering>`_ endpoint.

        **Metadata**

        Please review the `Metadata section for the "List Vulnerabilities" <#metadata>`_ endpoint.

        :param page_token: Its value must come from the ``links`` section of the response of the first request. Do not manually edit it.
        :type page_token: str, optional
        :param page_number: The page number to be retrieved. It should be equal or greater than ``1``
        :type page_number: int, optional
        :param filter_name: Filter by name. This field supports the usage of wildcards (*).
        :type filter_name: str, optional
        :param filter_type: Filter by type.
        :type filter_type: AssetType, optional
        :param filter_version_first: Filter by the first version of the asset since it has been vulnerable.
        :type filter_version_first: str, optional
        :param filter_version_last: Filter by the last detected version of the asset.
        :type filter_version_last: str, optional
        :param filter_repository_url: Filter by the repository url associated to the asset.
        :type filter_repository_url: str, optional
        :param filter_risks_in_production: Filter whether the asset is in production or not.
        :type filter_risks_in_production: bool, optional
        :param filter_risks_under_attack: Filter whether the asset (Service) is under attack or not.
        :type filter_risks_under_attack: bool, optional
        :param filter_risks_is_publicly_accessible: Filter whether the asset (Host) is publicly accessible or not.
        :type filter_risks_is_publicly_accessible: bool, optional
        :param filter_risks_has_privileged_access: Filter whether the asset (Host) has privileged access or not.
        :type filter_risks_has_privileged_access: bool, optional
        :param filter_risks_has_access_to_sensitive_data: Filter whether the asset (Host)  has access to sensitive data or not.
        :type filter_risks_has_access_to_sensitive_data: bool, optional
        :param filter_environments: Filter by environment.
        :type filter_environments: str, optional
        :param filter_teams: Filter by teams.
        :type filter_teams: str, optional
        :param filter_arch: Filter by architecture.
        :type filter_arch: str, optional
        :param filter_operating_system_name: Filter by operating system name.
        :type filter_operating_system_name: str, optional
        :param filter_operating_system_version: Filter by operating system version.
        :type filter_operating_system_version: str, optional
        :rtype: ListVulnerableAssetsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_token is not unset:
            kwargs["page_token"] = page_token

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_name is not unset:
            kwargs["filter_name"] = filter_name

        if filter_type is not unset:
            kwargs["filter_type"] = filter_type

        if filter_version_first is not unset:
            kwargs["filter_version_first"] = filter_version_first

        if filter_version_last is not unset:
            kwargs["filter_version_last"] = filter_version_last

        if filter_repository_url is not unset:
            kwargs["filter_repository_url"] = filter_repository_url

        if filter_risks_in_production is not unset:
            kwargs["filter_risks_in_production"] = filter_risks_in_production

        if filter_risks_under_attack is not unset:
            kwargs["filter_risks_under_attack"] = filter_risks_under_attack

        if filter_risks_is_publicly_accessible is not unset:
            kwargs["filter_risks_is_publicly_accessible"] = filter_risks_is_publicly_accessible

        if filter_risks_has_privileged_access is not unset:
            kwargs["filter_risks_has_privileged_access"] = filter_risks_has_privileged_access

        if filter_risks_has_access_to_sensitive_data is not unset:
            kwargs["filter_risks_has_access_to_sensitive_data"] = filter_risks_has_access_to_sensitive_data

        if filter_environments is not unset:
            kwargs["filter_environments"] = filter_environments

        if filter_teams is not unset:
            kwargs["filter_teams"] = filter_teams

        if filter_arch is not unset:
            kwargs["filter_arch"] = filter_arch

        if filter_operating_system_name is not unset:
            kwargs["filter_operating_system_name"] = filter_operating_system_name

        if filter_operating_system_version is not unset:
            kwargs["filter_operating_system_version"] = filter_operating_system_version

        return self._list_vulnerable_assets_endpoint.call_with_http_info(**kwargs)

    def mute_security_findings(
        self,
        body: MuteFindingsRequest,
    ) -> MuteFindingsResponse:
        """Mute or unmute security findings.

        Mute or unmute security findings.
        Mute security findings that you want to ignore, such as false positives, accepted risks, or findings with a pending fix. Datadog issue explorers hide muted findings by default, and muted misconfigurations no longer count toward the posture score. Datadog automatically unmutes findings when their ``expire_at`` date passes. To unmute them earlier, set ``is_muted`` to ``false``.
        You can mute or unmute up to 100 security findings per request. The request body must include ``is_muted`` and ``reason`` attributes. The allowed reasons depend on whether the finding is being muted or unmuted:

        * To mute a finding: ``PENDING_FIX`` , ``FALSE_POSITIVE`` , ``OTHER`` , ``NO_FIX`` , ``DUPLICATE`` , ``RISK_ACCEPTED``.
        * To unmute a finding: ``NO_PENDING_FIX`` , ``HUMAN_ERROR`` , ``NO_LONGER_ACCEPTED_RISK`` , ``OTHER``.

        :type body: MuteFindingsRequest
        :rtype: MuteFindingsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._mute_security_findings_endpoint.call_with_http_info(**kwargs)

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

    def record_security_monitoring_rule_hygiene_action(
        self,
        rule_id: str,
        body: SecurityMonitoringRuleHygieneActionRequest,
    ) -> SecurityMonitoringRuleHygieneActionResponse:
        """Record a rule's hygiene action.

        Record a hygiene action on a Cloud SIEM detection rule. ``MUTED`` overrides the rule's
        health status for 30 days. ``ACK`` overrides it until the rule's detection logic changes and
        the rule has health data for the new version. Updates that only change the rule's name,
        message, tags, or notifications do not end an ``ACK``. ``NO_ACTION`` clears any previous
        override.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :type body: SecurityMonitoringRuleHygieneActionRequest
        :rtype: SecurityMonitoringRuleHygieneActionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._record_security_monitoring_rule_hygiene_action_endpoint.call_with_http_info(**kwargs)

    def reorder_security_findings_automation_due_date_rules(
        self,
        body: DueDateRuleReorderRequest,
    ) -> DueDateRuleReorderResponse:
        """Reorder due date rules.

        Set the order in which due date rules are evaluated for the current organization.
        Datadog checks each finding against the due date rules in this order and applies only the first rule that matches.
        A rule only matches findings whose severity is listed in its ``action.due_days_per_severity``.
        The first item in ``data`` is evaluated first.
        ``data`` must list every due date rule exactly once, using the IDs that
        ``ListSecurityFindingsAutomationDueDateRules`` returns. If a rule is missing, unknown, or listed twice, the
        request fails with a ``422`` error and the order doesn't change. Datadog adds rules created later
        to the end of the evaluation order.

        :type body: DueDateRuleReorderRequest
        :rtype: DueDateRuleReorderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_security_findings_automation_due_date_rules_endpoint.call_with_http_info(**kwargs)

    def reorder_security_findings_automation_inbox_rules(
        self,
        body: InboxRuleReorderRequest,
    ) -> InboxRuleReorderResponse:
        """Reorder inbox rules.

        Set the order in which inbox rules are evaluated for the current organization.
        Datadog checks each finding against the inbox rules in this order and applies only the first rule that matches.
        Datadog checks the default inbox rules ( ``ListSecurityFindingsAutomationDefaultInboxRules`` ) before these rules.
        The first item in ``data`` is evaluated first.
        ``data`` must list every inbox rule exactly once, using the IDs that
        ``ListSecurityFindingsAutomationInboxRules`` returns. If a rule is missing, unknown, or listed twice, the
        request fails with a ``422`` error and the order doesn't change. Datadog adds rules created later
        to the end of the evaluation order.

        :type body: InboxRuleReorderRequest
        :rtype: InboxRuleReorderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_security_findings_automation_inbox_rules_endpoint.call_with_http_info(**kwargs)

    def reorder_security_findings_automation_mute_rules(
        self,
        body: MuteRuleReorderRequest,
    ) -> MuteRuleReorderResponse:
        """Reorder mute rules.

        Set the order in which mute rules are evaluated for the current organization.
        Datadog checks each finding against the mute rules in this order and applies only the first rule that matches.
        The first item in ``data`` is evaluated first.
        ``data`` must list every mute rule exactly once, using the IDs that
        ``ListSecurityFindingsAutomationMuteRules`` returns. If a rule is missing, unknown, or listed twice, the
        request fails with a ``422`` error and the order doesn't change. Datadog adds rules created later
        to the end of the order.

        :type body: MuteRuleReorderRequest
        :rtype: MuteRuleReorderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_security_findings_automation_mute_rules_endpoint.call_with_http_info(**kwargs)

    def reorder_security_findings_automation_severity_modifier_rules(
        self,
        body: SeverityModifierRuleReorderRequest,
    ) -> SeverityModifierRuleReorderResponse:
        """Reorder severity modifier rules.

        Set the order in which severity modifier rules are evaluated for the current organization.
        Datadog checks each finding against the severity modifier rules in this order and applies only
        the first rule that would change the severity of the finding.
        The first item in ``data`` is evaluated first.
        ``data`` must list every severity modifier rule exactly once, using the IDs that
        ``ListSecurityFindingsAutomationSeverityModifierRules`` returns. If a rule is missing, unknown, or listed twice, the
        request fails with a ``422`` error and the order doesn't change. Datadog adds rules created later
        to the end of the order.

        :type body: SeverityModifierRuleReorderRequest
        :rtype: SeverityModifierRuleReorderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_security_findings_automation_severity_modifier_rules_endpoint.call_with_http_info(**kwargs)

    def reorder_security_findings_automation_ticket_creation_rules(
        self,
        body: TicketCreationRuleReorderRequest,
    ) -> TicketCreationRuleReorderResponse:
        """Reorder ticket creation rules.

        Set the order in which ticket creation rules are evaluated for the current organization.
        Datadog checks each finding against the ticket creation rules in this order and applies only the first rule that matches.
        The first item in ``data`` is evaluated first.
        ``data`` must list every ticket creation rule exactly once, using the IDs that
        ``ListSecurityFindingsAutomationTicketCreationRules`` returns. If a rule is missing, unknown, or listed twice, the
        request fails with a ``422`` error and the order doesn't change. Datadog adds rules created later
        to the end of the order.

        :type body: TicketCreationRuleReorderRequest
        :rtype: TicketCreationRuleReorderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_security_findings_automation_ticket_creation_rules_endpoint.call_with_http_info(**kwargs)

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

        Each group includes one remediation details object, which describes the change to make: ``package_update`` for
        library vulnerabilities ( ``library_vulnerability`` ), or ``image_update`` for host and container vulnerabilities
        ( ``host_and_container_vulnerability`` ).

        Groups are computed from the attributes of security findings, described in the
        `security findings schema <https://docs.datadoghq.com/security/guide/findings-schema/>`_. The description of
        each remediation details object lists the findings that the group gathers and the attribute each field comes
        from.

        For a closed group with no open findings, the counts and query cover its auto-closed findings.

        In addition to one of the permissions listed below, this endpoint requires the ``cases_read`` permission.

        :param filter_finding_type: Returns only groups of findings with this ``@finding_type`` value. To match more than one finding type,
            repeat the parameter.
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

        :param filter_finding_type: Returns only groups of findings with this ``@finding_type`` value. To match more than one finding type,
            repeat the parameter.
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

    def search_security_findings(
        self,
        body: SecurityFindingsSearchRequest,
    ) -> ListSecurityFindingsResponse:
        """Search security findings.

        Get a list of security findings that match a search query. `See the schema for security findings <https://docs.datadoghq.com/security/guide/findings-schema/>`_.

        This endpoint takes the query, sort, and pagination in a JSON request body. ``ListSecurityFindings`` ( ``GET /api/v2/security/findings`` ) accepts the same parameters as URL query parameters and returns the same results, so pick by how you want to send them. Use this endpoint to send the query without URL encoding, for example when it has many quotes, parentheses, or spaces. To get the next page, send ``meta.page.after`` as ``data.attributes.page.cursor`` in the request body. The ``links.next`` URL always points to ``ListSecurityFindings`` , with the query in the URL.

        Use this endpoint rather than ``ListFindings`` ( ``GET /api/v2/posture_management/findings`` ), which uses the legacy security findings data model and is planned for deprecation.

        **Query Syntax**

        The API uses the logs query syntax. Findings attributes (living in the attributes.attributes. namespace) are prefixed by @ when queried. Tags are queried without a prefix.

        Example: ``@severity:(critical OR high) @status:open team:platform``

        :type body: SecurityFindingsSearchRequest
        :rtype: ListSecurityFindingsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._search_security_findings_endpoint.call_with_http_info(**kwargs)

    def search_security_findings_with_pagination(
        self,
        body: SecurityFindingsSearchRequest,
    ) -> collections.abc.Iterable[SecurityFindingsData]:
        """Search security findings.

        Provide a paginated version of :meth:`search_security_findings`, returning all items.

        :type body: SecurityFindingsSearchRequest

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[SecurityFindingsData]
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        local_page_size = get_attribute_from_path(kwargs, "body.data.attributes.page.limit", 10)
        endpoint = self._search_security_findings_endpoint
        set_attribute_from_path(kwargs, "body.data.attributes.page.limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "body.data.attributes.page.cursor",
            "cursor_path": "meta.page.after",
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

        ``filter.query`` uses the same search syntax as the Signals Explorer: free text,
        ``key:value`` terms (for example ``source:cloudtrail`` , ``env:prod`` , or ``status:high`` ), and
        ``@`` -prefixed attributes such as ``@workflow.rule.type:log_detection`` or
        ``@workflow.triage.state:open``. Combine terms with ``AND`` , ``OR`` , and ``-``.
        Rule tags are copied to the signals a rule generates, so signals from AI Guard
        detection rules match ``ai_guard_rule:true``.

        ``filter.from`` and ``filter.to`` are ISO 8601 timestamps (date-time values in the SDKs).
        Over raw HTTP, the API also accepts a Unix timestamp in milliseconds or a relative time
        such as ``now-15m``. SDK callers convert those to a date-time first. Without them, the
        search covers the last 15 minutes. With the default ``sort`` ( ``timestamp`` ), the newest signals come
        first. ``-timestamp`` returns the oldest first. To read past the first page, pass
        ``meta.page.after`` from the response as ``page.cursor``. Use a signal's ``id`` with
        ``GetSecurityMonitoringSignal`` for its full details.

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

    def send_security_findings_notification_preview(
        self,
        body: PreviewFindingNotificationRuleRequest,
    ) -> FindingNotificationPreviewResponse:
        """Send a findings notification preview.

        Send a test notification for an unsaved notification rule, to check that its targets are configured correctly. No rule is saved. Trial organizations can't use email address targets: the request returns 400. For dynamic routing, the test notification is sent to the fallback target. The response has one preview result per finding type in the rule. ``success`` means a matching finding was found and the test notification was queued. ``default`` means no matching finding was found and a placeholder test notification was queued instead. ``error`` means the test notification couldn't be built or queued. A queued notification can still fail to reach its target later, for example when the target's integration isn't configured, and the response doesn't report it.

        :type body: PreviewFindingNotificationRuleRequest
        :rtype: FindingNotificationPreviewResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._send_security_findings_notification_preview_endpoint.call_with_http_info(**kwargs)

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

    def update_custom_framework(
        self,
        handle: str,
        version: str,
        body: UpdateCustomFrameworkRequest,
    ) -> UpdateCustomFrameworkResponse:
        """Update a custom framework.

        Update a custom framework.

        :param handle: The framework handle
        :type handle: str
        :param version: The framework version
        :type version: str
        :type body: UpdateCustomFrameworkRequest
        :rtype: UpdateCustomFrameworkResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["handle"] = handle

        kwargs["version"] = version

        kwargs["body"] = body

        return self._update_custom_framework_endpoint.call_with_http_info(**kwargs)

    def update_findings_assignee(
        self,
        body: AssigneeRequest,
    ) -> AssigneeResponse:
        """Assign or unassign security findings.

        Assign or unassign security findings.
        You can assign up to 100 security findings per request. Set ``assignee_id`` to the unique identifier of the Datadog user you want to assign the findings to. Omit ``assignee_id`` (or set it to ``null`` ) to unassign the findings. Per-finding warnings and failures are returned in the response ``meta`` object.

        :type body: AssigneeRequest
        :rtype: AssigneeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_findings_assignee_endpoint.call_with_http_info(**kwargs)

    def update_findings_severity(
        self,
        body: SeverityOverrideRequest,
    ) -> SeverityOverrideResponse:
        """Override the severity of security findings.

        Set or clear the manual severity override of security findings.

        You can update up to 100 security findings per request.
        Use the ``set`` action with a ``value`` to apply a manual severity override.
        The allowed values are ``critical`` , ``high`` , ``medium`` , ``low`` , and ``info``.
        ``value`` is required for ``set`` and must be omitted for ``clear``.
        The ``info`` value sets the lowest severity the finding type allows.
        Use the ``clear`` action to remove a manual severity override.
        ``clear`` does not remove a severity set by an automation rule.
        The optional ``description`` is accepted with both actions and has a limit of 280 characters.

        Auto-closed findings are excluded.
        Findings whose severity was set by an automation rule are skipped and listed in the response ``meta.warnings``.
        If every finding is skipped this way, the request fails with a ``400`` error.
        Findings that cannot be found are skipped without a warning.
        The request fails with a ``404`` error only if none of the findings can be found.

        :type body: SeverityOverrideRequest
        :rtype: SeverityOverrideResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_findings_severity_endpoint.call_with_http_info(**kwargs)

    def update_resource_evaluation_filters(
        self,
        body: UpdateResourceEvaluationFiltersRequest,
    ) -> UpdateResourceEvaluationFiltersResponse:
        """Update resource filters.

        Update resource filters.

        :type body: UpdateResourceEvaluationFiltersRequest
        :rtype: UpdateResourceEvaluationFiltersResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_resource_evaluation_filters_endpoint.call_with_http_info(**kwargs)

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

    def update_security_findings_automation_due_date_rule(
        self,
        rule_id: UUID,
        body: DueDateRuleUpdateRequest,
    ) -> DueDateRuleResponse:
        """Update a due date rule.

        Update a due date rule by ID.
        This request replaces the whole rule. Send every attribute you want to keep, because the API clears
        optional fields you omit and saves an omitted ``enabled`` as ``false``. The rule keeps its ID and
        its position in the evaluation order.

        :param rule_id: The ID of the due date rule, as returned by ``ListSecurityFindingsAutomationDueDateRules`` or ``CreateSecurityFindingsAutomationDueDateRule``.
        :type rule_id: UUID
        :type body: DueDateRuleUpdateRequest
        :rtype: DueDateRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_findings_automation_due_date_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_findings_automation_inbox_rule(
        self,
        rule_id: UUID,
        body: InboxRuleUpdateRequest,
    ) -> InboxRuleResponse:
        """Update an inbox rule.

        Update an inbox rule by ID.
        This request replaces the whole rule. Send every attribute you want to keep, because the API clears
        optional fields you omit and saves an omitted ``enabled`` as ``false``. The rule keeps its ID and
        its position in the evaluation order.

        :param rule_id: The ID of the inbox rule, as returned by ``ListSecurityFindingsAutomationInboxRules`` or ``CreateSecurityFindingsAutomationInboxRule``.
        :type rule_id: UUID
        :type body: InboxRuleUpdateRequest
        :rtype: InboxRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_findings_automation_inbox_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_findings_automation_mute_rule(
        self,
        rule_id: UUID,
        body: MuteRuleUpdateRequest,
    ) -> MuteRuleResponse:
        """Update a mute rule.

        Update a mute rule by ID.
        This request replaces the whole rule. Send every attribute you want to keep, because the API clears
        optional fields you omit and saves an omitted ``enabled`` as ``false``. The rule keeps its ID and
        its position in the evaluation order.

        :param rule_id: The ID of the mute rule, as returned by ``ListSecurityFindingsAutomationMuteRules`` or ``CreateSecurityFindingsAutomationMuteRule``.
        :type rule_id: UUID
        :type body: MuteRuleUpdateRequest
        :rtype: MuteRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_findings_automation_mute_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_findings_automation_severity_modifier_rule(
        self,
        rule_id: UUID,
        body: SeverityModifierRuleUpdateRequest,
    ) -> SeverityModifierRuleResponse:
        """Update a severity modifier rule.

        Update a severity modifier rule by ID.
        This request replaces the whole rule. Send every attribute you want to keep, because the API clears
        optional fields you omit and saves an omitted ``enabled`` as ``false``. The rule keeps its ID and
        its position in the evaluation order.

        :param rule_id: The ID of the severity modifier rule, as returned by ``ListSecurityFindingsAutomationSeverityModifierRules`` or ``CreateSecurityFindingsAutomationSeverityModifierRule``.
        :type rule_id: UUID
        :type body: SeverityModifierRuleUpdateRequest
        :rtype: SeverityModifierRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_findings_automation_severity_modifier_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_findings_automation_ticket_creation_rule(
        self,
        rule_id: UUID,
        body: TicketCreationRuleUpdateRequest,
    ) -> TicketCreationRuleResponse:
        """Update a ticket creation rule.

        Update a ticket creation rule by ID.
        This request replaces the whole rule. Send every attribute you want to keep, because the API clears
        optional fields you omit and saves an omitted ``enabled`` as ``false``. The rule keeps its ID and
        its position in the evaluation order.
        To re-enable a rule that Datadog disabled after a ticketing integration error, update it.
        Updating a rule clears ``action.auto_disabled_reason``.

        :param rule_id: The ID of the ticket creation rule, as returned by ``ListSecurityFindingsAutomationTicketCreationRules`` or ``CreateSecurityFindingsAutomationTicketCreationRule``.
        :type rule_id: UUID
        :type body: TicketCreationRuleUpdateRequest
        :rtype: TicketCreationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_findings_automation_ticket_creation_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_findings_notification_rule(
        self,
        notification_rule_id: str,
        body: UpdateFindingNotificationRuleRequest,
    ) -> FindingNotificationRuleResponse:
        """Update a findings notification rule.

        Update a notification rule for security findings by replacing all of its attributes. Rule names must be unique in the organization (case-insensitive); a duplicate name returns 409. Trial organizations can't use email address targets: the request returns 400.

        :param notification_rule_id: The ID of the notification rule, as returned in ``data[].id`` by ``ListSecurityFindingsNotificationRules`` or ``CreateSecurityFindingsNotificationRule``.
        :type notification_rule_id: str
        :type body: UpdateFindingNotificationRuleRequest
        :rtype: FindingNotificationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["notification_rule_id"] = notification_rule_id

        kwargs["body"] = body

        return self._update_security_findings_notification_rule_endpoint.call_with_http_info(**kwargs)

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
        Get the current definition with ``GetSecurityMonitoringRule`` first, change it, and send
        the full field back. ``queries[].query`` , ``cases`` , and ``notifications`` follow the same
        syntax as in ``CreateSecurityMonitoringRule``.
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

    def update_signal_grouping_strategy(
        self,
        strategy_id: str,
        body: SignalGroupingStrategyUpdateRequest,
    ) -> SignalGroupingStrategyResponse:
        """Update a user-defined signal grouping strategy.

        Update a user-defined signal grouping strategy. Returns a 409 ``version_conflict`` error when ``version`` is not the stored version, a 400 ``operation_not_supported`` error for a system-defined strategy, and a 403 ``feature_not_enabled`` error when user-defined strategies are not enabled for the organization.

        :param strategy_id: The identifier of the signal grouping strategy.
        :type strategy_id: str
        :type body: SignalGroupingStrategyUpdateRequest
        :rtype: SignalGroupingStrategyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["strategy_id"] = strategy_id

        kwargs["body"] = body

        return self._update_signal_grouping_strategy_endpoint.call_with_http_info(**kwargs)

    def update_signal_grouping_strategy_configuration(
        self,
        strategy_id: str,
        body: SignalGroupingStrategyConfigurationUpdateRequest,
    ) -> SignalGroupingStrategyConfigurationResponse:
        """Update a signal grouping strategy configuration.

        Create or update the configuration of a signal grouping strategy. ``values`` must match the ``configuration_schema`` of the strategy. Only system-defined strategies have a configuration. For a user-defined strategy, set ``spec.related.lookback`` on the strategy instead.

        :param strategy_id: The identifier of the signal grouping strategy.
        :type strategy_id: str
        :type body: SignalGroupingStrategyConfigurationUpdateRequest
        :rtype: SignalGroupingStrategyConfigurationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["strategy_id"] = strategy_id

        kwargs["body"] = body

        return self._update_signal_grouping_strategy_configuration_endpoint.call_with_http_info(**kwargs)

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
