from datadog_api_client_case_management.v2.model.api_error_response import APIErrorResponse
from datadog_api_client_case_management.v2.model.any_value import AnyValue
from datadog_api_client_case_management.v2.model.any_value_item import AnyValueItem
from datadog_api_client_case_management.v2.model.any_value_object import AnyValueObject
from datadog_api_client_case_management.v2.model.auto_close_inactive_cases import AutoCloseInactiveCases
from datadog_api_client_case_management.v2.model.auto_transition_assigned_cases import AutoTransitionAssignedCases
from datadog_api_client_case_management.v2.model.automation_rule import AutomationRule
from datadog_api_client_case_management.v2.model.automation_rule_action import AutomationRuleAction
from datadog_api_client_case_management.v2.model.automation_rule_action_data import AutomationRuleActionData
from datadog_api_client_case_management.v2.model.automation_rule_action_type import AutomationRuleActionType
from datadog_api_client_case_management.v2.model.automation_rule_attributes import AutomationRuleAttributes
from datadog_api_client_case_management.v2.model.automation_rule_create import AutomationRuleCreate
from datadog_api_client_case_management.v2.model.automation_rule_create_attributes import AutomationRuleCreateAttributes
from datadog_api_client_case_management.v2.model.automation_rule_create_request import AutomationRuleCreateRequest
from datadog_api_client_case_management.v2.model.automation_rule_relationships import AutomationRuleRelationships
from datadog_api_client_case_management.v2.model.automation_rule_response import AutomationRuleResponse
from datadog_api_client_case_management.v2.model.automation_rule_trigger import AutomationRuleTrigger
from datadog_api_client_case_management.v2.model.automation_rule_trigger_data import AutomationRuleTriggerData
from datadog_api_client_case_management.v2.model.automation_rule_trigger_type import AutomationRuleTriggerType
from datadog_api_client_case_management.v2.model.automation_rule_update import AutomationRuleUpdate
from datadog_api_client_case_management.v2.model.automation_rule_update_request import AutomationRuleUpdateRequest
from datadog_api_client_case_management.v2.model.automation_rules_response import AutomationRulesResponse
from datadog_api_client_case_management.v2.model.case import Case
from datadog_api_client_case_management.v2.model.case3rd_party_ticket_status import Case3rdPartyTicketStatus
from datadog_api_client_case_management.v2.model.case_aggregate_group import CaseAggregateGroup
from datadog_api_client_case_management.v2.model.case_aggregate_group_by import CaseAggregateGroupBy
from datadog_api_client_case_management.v2.model.case_aggregate_request import CaseAggregateRequest
from datadog_api_client_case_management.v2.model.case_aggregate_request_attributes import CaseAggregateRequestAttributes
from datadog_api_client_case_management.v2.model.case_aggregate_request_data import CaseAggregateRequestData
from datadog_api_client_case_management.v2.model.case_aggregate_resource_type import CaseAggregateResourceType
from datadog_api_client_case_management.v2.model.case_aggregate_response import CaseAggregateResponse
from datadog_api_client_case_management.v2.model.case_aggregate_response_attributes import (
    CaseAggregateResponseAttributes,
)
from datadog_api_client_case_management.v2.model.case_aggregate_response_data import CaseAggregateResponseData
from datadog_api_client_case_management.v2.model.case_assign import CaseAssign
from datadog_api_client_case_management.v2.model.case_assign_attributes import CaseAssignAttributes
from datadog_api_client_case_management.v2.model.case_assign_request import CaseAssignRequest
from datadog_api_client_case_management.v2.model.case_attributes import CaseAttributes
from datadog_api_client_case_management.v2.model.case_automation_rule_resource_type import (
    CaseAutomationRuleResourceType,
)
from datadog_api_client_case_management.v2.model.case_automation_rule_state import CaseAutomationRuleState
from datadog_api_client_case_management.v2.model.case_bulk_action_type import CaseBulkActionType
from datadog_api_client_case_management.v2.model.case_bulk_resource_type import CaseBulkResourceType
from datadog_api_client_case_management.v2.model.case_bulk_update_request import CaseBulkUpdateRequest
from datadog_api_client_case_management.v2.model.case_bulk_update_request_attributes import (
    CaseBulkUpdateRequestAttributes,
)
from datadog_api_client_case_management.v2.model.case_bulk_update_request_data import CaseBulkUpdateRequestData
from datadog_api_client_case_management.v2.model.case_comment import CaseComment
from datadog_api_client_case_management.v2.model.case_comment_attributes import CaseCommentAttributes
from datadog_api_client_case_management.v2.model.case_comment_request import CaseCommentRequest
from datadog_api_client_case_management.v2.model.case_count_group import CaseCountGroup
from datadog_api_client_case_management.v2.model.case_count_group_value import CaseCountGroupValue
from datadog_api_client_case_management.v2.model.case_count_response import CaseCountResponse
from datadog_api_client_case_management.v2.model.case_count_response_attributes import CaseCountResponseAttributes
from datadog_api_client_case_management.v2.model.case_count_response_data import CaseCountResponseData
from datadog_api_client_case_management.v2.model.case_create import CaseCreate
from datadog_api_client_case_management.v2.model.case_create_attributes import CaseCreateAttributes
from datadog_api_client_case_management.v2.model.case_create_relationships import CaseCreateRelationships
from datadog_api_client_case_management.v2.model.case_create_request import CaseCreateRequest
from datadog_api_client_case_management.v2.model.case_empty import CaseEmpty
from datadog_api_client_case_management.v2.model.case_empty_request import CaseEmptyRequest
from datadog_api_client_case_management.v2.model.case_insight import CaseInsight
from datadog_api_client_case_management.v2.model.case_insight_type import CaseInsightType
from datadog_api_client_case_management.v2.model.case_insights_attributes import CaseInsightsAttributes
from datadog_api_client_case_management.v2.model.case_insights_data import CaseInsightsData
from datadog_api_client_case_management.v2.model.case_insights_request import CaseInsightsRequest
from datadog_api_client_case_management.v2.model.case_investigation_notebook_create_data import (
    CaseInvestigationNotebookCreateData,
)
from datadog_api_client_case_management.v2.model.case_investigation_notebook_create_request import (
    CaseInvestigationNotebookCreateRequest,
)
from datadog_api_client_case_management.v2.model.case_investigation_notebook_resource_type import (
    CaseInvestigationNotebookResourceType,
)
from datadog_api_client_case_management.v2.model.case_link import CaseLink
from datadog_api_client_case_management.v2.model.case_link_attributes import CaseLinkAttributes
from datadog_api_client_case_management.v2.model.case_link_create import CaseLinkCreate
from datadog_api_client_case_management.v2.model.case_link_create_request import CaseLinkCreateRequest
from datadog_api_client_case_management.v2.model.case_link_resource_type import CaseLinkResourceType
from datadog_api_client_case_management.v2.model.case_link_response import CaseLinkResponse
from datadog_api_client_case_management.v2.model.case_links_response import CaseLinksResponse
from datadog_api_client_case_management.v2.model.case_notification_rule import CaseNotificationRule
from datadog_api_client_case_management.v2.model.case_notification_rule_attributes import CaseNotificationRuleAttributes
from datadog_api_client_case_management.v2.model.case_notification_rule_create import CaseNotificationRuleCreate
from datadog_api_client_case_management.v2.model.case_notification_rule_create_attributes import (
    CaseNotificationRuleCreateAttributes,
)
from datadog_api_client_case_management.v2.model.case_notification_rule_create_request import (
    CaseNotificationRuleCreateRequest,
)
from datadog_api_client_case_management.v2.model.case_notification_rule_recipient import CaseNotificationRuleRecipient
from datadog_api_client_case_management.v2.model.case_notification_rule_recipient_data import (
    CaseNotificationRuleRecipientData,
)
from datadog_api_client_case_management.v2.model.case_notification_rule_resource_type import (
    CaseNotificationRuleResourceType,
)
from datadog_api_client_case_management.v2.model.case_notification_rule_response import CaseNotificationRuleResponse
from datadog_api_client_case_management.v2.model.case_notification_rule_trigger import CaseNotificationRuleTrigger
from datadog_api_client_case_management.v2.model.case_notification_rule_trigger_data import (
    CaseNotificationRuleTriggerData,
)
from datadog_api_client_case_management.v2.model.case_notification_rule_update import CaseNotificationRuleUpdate
from datadog_api_client_case_management.v2.model.case_notification_rule_update_request import (
    CaseNotificationRuleUpdateRequest,
)
from datadog_api_client_case_management.v2.model.case_notification_rules_response import CaseNotificationRulesResponse
from datadog_api_client_case_management.v2.model.case_object_attributes import CaseObjectAttributes
from datadog_api_client_case_management.v2.model.case_priority import CasePriority
from datadog_api_client_case_management.v2.model.case_relationships import CaseRelationships
from datadog_api_client_case_management.v2.model.case_resource_type import CaseResourceType
from datadog_api_client_case_management.v2.model.case_response import CaseResponse
from datadog_api_client_case_management.v2.model.case_sortable_field import CaseSortableField
from datadog_api_client_case_management.v2.model.case_status import CaseStatus
from datadog_api_client_case_management.v2.model.case_status_group import CaseStatusGroup
from datadog_api_client_case_management.v2.model.case_type import CaseType
from datadog_api_client_case_management.v2.model.case_type_create import CaseTypeCreate
from datadog_api_client_case_management.v2.model.case_type_create_request import CaseTypeCreateRequest
from datadog_api_client_case_management.v2.model.case_type_resource import CaseTypeResource
from datadog_api_client_case_management.v2.model.case_type_resource_attributes import CaseTypeResourceAttributes
from datadog_api_client_case_management.v2.model.case_type_resource_type import CaseTypeResourceType
from datadog_api_client_case_management.v2.model.case_type_response import CaseTypeResponse
from datadog_api_client_case_management.v2.model.case_type_update import CaseTypeUpdate
from datadog_api_client_case_management.v2.model.case_type_update_request import CaseTypeUpdateRequest
from datadog_api_client_case_management.v2.model.case_types_response import CaseTypesResponse
from datadog_api_client_case_management.v2.model.case_update_attributes import CaseUpdateAttributes
from datadog_api_client_case_management.v2.model.case_update_attributes_attributes import CaseUpdateAttributesAttributes
from datadog_api_client_case_management.v2.model.case_update_attributes_request import CaseUpdateAttributesRequest
from datadog_api_client_case_management.v2.model.case_update_comment import CaseUpdateComment
from datadog_api_client_case_management.v2.model.case_update_comment_attributes import CaseUpdateCommentAttributes
from datadog_api_client_case_management.v2.model.case_update_comment_request import CaseUpdateCommentRequest
from datadog_api_client_case_management.v2.model.case_update_custom_attribute import CaseUpdateCustomAttribute
from datadog_api_client_case_management.v2.model.case_update_custom_attribute_request import (
    CaseUpdateCustomAttributeRequest,
)
from datadog_api_client_case_management.v2.model.case_update_description import CaseUpdateDescription
from datadog_api_client_case_management.v2.model.case_update_description_attributes import (
    CaseUpdateDescriptionAttributes,
)
from datadog_api_client_case_management.v2.model.case_update_description_request import CaseUpdateDescriptionRequest
from datadog_api_client_case_management.v2.model.case_update_due_date import CaseUpdateDueDate
from datadog_api_client_case_management.v2.model.case_update_due_date_attributes import CaseUpdateDueDateAttributes
from datadog_api_client_case_management.v2.model.case_update_due_date_request import CaseUpdateDueDateRequest
from datadog_api_client_case_management.v2.model.case_update_priority import CaseUpdatePriority
from datadog_api_client_case_management.v2.model.case_update_priority_attributes import CaseUpdatePriorityAttributes
from datadog_api_client_case_management.v2.model.case_update_priority_request import CaseUpdatePriorityRequest
from datadog_api_client_case_management.v2.model.case_update_resolved_reason import CaseUpdateResolvedReason
from datadog_api_client_case_management.v2.model.case_update_resolved_reason_attributes import (
    CaseUpdateResolvedReasonAttributes,
)
from datadog_api_client_case_management.v2.model.case_update_resolved_reason_request import (
    CaseUpdateResolvedReasonRequest,
)
from datadog_api_client_case_management.v2.model.case_update_status import CaseUpdateStatus
from datadog_api_client_case_management.v2.model.case_update_status_attributes import CaseUpdateStatusAttributes
from datadog_api_client_case_management.v2.model.case_update_status_request import CaseUpdateStatusRequest
from datadog_api_client_case_management.v2.model.case_update_title import CaseUpdateTitle
from datadog_api_client_case_management.v2.model.case_update_title_attributes import CaseUpdateTitleAttributes
from datadog_api_client_case_management.v2.model.case_update_title_request import CaseUpdateTitleRequest
from datadog_api_client_case_management.v2.model.case_view import CaseView
from datadog_api_client_case_management.v2.model.case_view_attributes import CaseViewAttributes
from datadog_api_client_case_management.v2.model.case_view_create import CaseViewCreate
from datadog_api_client_case_management.v2.model.case_view_create_attributes import CaseViewCreateAttributes
from datadog_api_client_case_management.v2.model.case_view_create_request import CaseViewCreateRequest
from datadog_api_client_case_management.v2.model.case_view_relationships import CaseViewRelationships
from datadog_api_client_case_management.v2.model.case_view_resource_type import CaseViewResourceType
from datadog_api_client_case_management.v2.model.case_view_response import CaseViewResponse
from datadog_api_client_case_management.v2.model.case_view_update import CaseViewUpdate
from datadog_api_client_case_management.v2.model.case_view_update_attributes import CaseViewUpdateAttributes
from datadog_api_client_case_management.v2.model.case_view_update_request import CaseViewUpdateRequest
from datadog_api_client_case_management.v2.model.case_views_response import CaseViewsResponse
from datadog_api_client_case_management.v2.model.case_watcher import CaseWatcher
from datadog_api_client_case_management.v2.model.case_watcher_relationships import CaseWatcherRelationships
from datadog_api_client_case_management.v2.model.case_watcher_resource_type import CaseWatcherResourceType
from datadog_api_client_case_management.v2.model.case_watcher_user_relationship import CaseWatcherUserRelationship
from datadog_api_client_case_management.v2.model.case_watchers_response import CaseWatchersResponse
from datadog_api_client_case_management.v2.model.cases_response import CasesResponse
from datadog_api_client_case_management.v2.model.cases_response_meta import CasesResponseMeta
from datadog_api_client_case_management.v2.model.cases_response_meta_pagination import CasesResponseMetaPagination
from datadog_api_client_case_management.v2.model.change_request_branch_create_attributes import (
    ChangeRequestBranchCreateAttributes,
)
from datadog_api_client_case_management.v2.model.change_request_branch_create_data import ChangeRequestBranchCreateData
from datadog_api_client_case_management.v2.model.change_request_branch_create_request import (
    ChangeRequestBranchCreateRequest,
)
from datadog_api_client_case_management.v2.model.change_request_branch_resource_type import (
    ChangeRequestBranchResourceType,
)
from datadog_api_client_case_management.v2.model.change_request_change_type import ChangeRequestChangeType
from datadog_api_client_case_management.v2.model.change_request_create_attributes import ChangeRequestCreateAttributes
from datadog_api_client_case_management.v2.model.change_request_create_data import ChangeRequestCreateData
from datadog_api_client_case_management.v2.model.change_request_create_request import ChangeRequestCreateRequest
from datadog_api_client_case_management.v2.model.change_request_decision_create_attributes import (
    ChangeRequestDecisionCreateAttributes,
)
from datadog_api_client_case_management.v2.model.change_request_decision_create_item import (
    ChangeRequestDecisionCreateItem,
)
from datadog_api_client_case_management.v2.model.change_request_decision_create_relationships import (
    ChangeRequestDecisionCreateRelationships,
)
from datadog_api_client_case_management.v2.model.change_request_decision_relationship_data import (
    ChangeRequestDecisionRelationshipData,
)
from datadog_api_client_case_management.v2.model.change_request_decision_relationships import (
    ChangeRequestDecisionRelationships,
)
from datadog_api_client_case_management.v2.model.change_request_decision_resource_type import (
    ChangeRequestDecisionResourceType,
)
from datadog_api_client_case_management.v2.model.change_request_decision_response_attributes import (
    ChangeRequestDecisionResponseAttributes,
)
from datadog_api_client_case_management.v2.model.change_request_decision_status_type import (
    ChangeRequestDecisionStatusType,
)
from datadog_api_client_case_management.v2.model.change_request_decision_update_data import (
    ChangeRequestDecisionUpdateData,
)
from datadog_api_client_case_management.v2.model.change_request_decision_update_data_attributes import (
    ChangeRequestDecisionUpdateDataAttributes,
)
from datadog_api_client_case_management.v2.model.change_request_decision_update_data_relationships import (
    ChangeRequestDecisionUpdateDataRelationships,
)
from datadog_api_client_case_management.v2.model.change_request_decision_update_request import (
    ChangeRequestDecisionUpdateRequest,
)
from datadog_api_client_case_management.v2.model.change_request_decisions_relationship import (
    ChangeRequestDecisionsRelationship,
)
from datadog_api_client_case_management.v2.model.change_request_included_decision import ChangeRequestIncludedDecision
from datadog_api_client_case_management.v2.model.change_request_included_item import ChangeRequestIncludedItem
from datadog_api_client_case_management.v2.model.change_request_included_user import ChangeRequestIncludedUser
from datadog_api_client_case_management.v2.model.change_request_included_user_attributes import (
    ChangeRequestIncludedUserAttributes,
)
from datadog_api_client_case_management.v2.model.change_request_object_attributes import ChangeRequestObjectAttributes
from datadog_api_client_case_management.v2.model.change_request_relationships import ChangeRequestRelationships
from datadog_api_client_case_management.v2.model.change_request_resource_type import ChangeRequestResourceType
from datadog_api_client_case_management.v2.model.change_request_response import ChangeRequestResponse
from datadog_api_client_case_management.v2.model.change_request_response_attributes import (
    ChangeRequestResponseAttributes,
)
from datadog_api_client_case_management.v2.model.change_request_response_data import ChangeRequestResponseData
from datadog_api_client_case_management.v2.model.change_request_risk_level import ChangeRequestRiskLevel
from datadog_api_client_case_management.v2.model.change_request_update_attributes import ChangeRequestUpdateAttributes
from datadog_api_client_case_management.v2.model.change_request_update_data import ChangeRequestUpdateData
from datadog_api_client_case_management.v2.model.change_request_update_relationships import (
    ChangeRequestUpdateRelationships,
)
from datadog_api_client_case_management.v2.model.change_request_update_request import ChangeRequestUpdateRequest
from datadog_api_client_case_management.v2.model.change_request_user_relationship import ChangeRequestUserRelationship
from datadog_api_client_case_management.v2.model.change_request_user_relationship_data import (
    ChangeRequestUserRelationshipData,
)
from datadog_api_client_case_management.v2.model.custom_attribute_config import CustomAttributeConfig
from datadog_api_client_case_management.v2.model.custom_attribute_config_attributes_create import (
    CustomAttributeConfigAttributesCreate,
)
from datadog_api_client_case_management.v2.model.custom_attribute_config_create import CustomAttributeConfigCreate
from datadog_api_client_case_management.v2.model.custom_attribute_config_create_request import (
    CustomAttributeConfigCreateRequest,
)
from datadog_api_client_case_management.v2.model.custom_attribute_config_resource_attributes import (
    CustomAttributeConfigResourceAttributes,
)
from datadog_api_client_case_management.v2.model.custom_attribute_config_resource_type import (
    CustomAttributeConfigResourceType,
)
from datadog_api_client_case_management.v2.model.custom_attribute_config_response import CustomAttributeConfigResponse
from datadog_api_client_case_management.v2.model.custom_attribute_config_update import CustomAttributeConfigUpdate
from datadog_api_client_case_management.v2.model.custom_attribute_config_update_attributes import (
    CustomAttributeConfigUpdateAttributes,
)
from datadog_api_client_case_management.v2.model.custom_attribute_config_update_request import (
    CustomAttributeConfigUpdateRequest,
)
from datadog_api_client_case_management.v2.model.custom_attribute_configs_response import CustomAttributeConfigsResponse
from datadog_api_client_case_management.v2.model.custom_attribute_select_option import CustomAttributeSelectOption
from datadog_api_client_case_management.v2.model.custom_attribute_type import CustomAttributeType
from datadog_api_client_case_management.v2.model.custom_attribute_type_data import CustomAttributeTypeData
from datadog_api_client_case_management.v2.model.custom_attribute_value import CustomAttributeValue
from datadog_api_client_case_management.v2.model.custom_attribute_values_union import CustomAttributeValuesUnion
from datadog_api_client_case_management.v2.model.incident_relationship_data import IncidentRelationshipData
from datadog_api_client_case_management.v2.model.incident_resource_type import IncidentResourceType
from datadog_api_client_case_management.v2.model.integration_incident import IntegrationIncident
from datadog_api_client_case_management.v2.model.integration_incident_field_mappings_items import (
    IntegrationIncidentFieldMappingsItems,
)
from datadog_api_client_case_management.v2.model.integration_incident_severity_config import (
    IntegrationIncidentSeverityConfig,
)
from datadog_api_client_case_management.v2.model.integration_jira import IntegrationJira
from datadog_api_client_case_management.v2.model.integration_jira_auto_creation import IntegrationJiraAutoCreation
from datadog_api_client_case_management.v2.model.integration_jira_metadata import IntegrationJiraMetadata
from datadog_api_client_case_management.v2.model.integration_jira_sync import IntegrationJiraSync
from datadog_api_client_case_management.v2.model.integration_jira_sync_due_date import IntegrationJiraSyncDueDate
from datadog_api_client_case_management.v2.model.integration_jira_sync_properties import IntegrationJiraSyncProperties
from datadog_api_client_case_management.v2.model.integration_jira_sync_properties_custom_fields_additional_properties import (
    IntegrationJiraSyncPropertiesCustomFieldsAdditionalProperties,
)
from datadog_api_client_case_management.v2.model.integration_monitor import IntegrationMonitor
from datadog_api_client_case_management.v2.model.integration_on_call import IntegrationOnCall
from datadog_api_client_case_management.v2.model.integration_on_call_escalation_queries_items import (
    IntegrationOnCallEscalationQueriesItems,
)
from datadog_api_client_case_management.v2.model.integration_on_call_escalation_queries_items_target import (
    IntegrationOnCallEscalationQueriesItemsTarget,
)
from datadog_api_client_case_management.v2.model.integration_service_now import IntegrationServiceNow
from datadog_api_client_case_management.v2.model.integration_service_now_auto_creation import (
    IntegrationServiceNowAutoCreation,
)
from datadog_api_client_case_management.v2.model.integration_service_now_sync_config import (
    IntegrationServiceNowSyncConfig,
)
from datadog_api_client_case_management.v2.model.integration_service_now_sync_config139772721534496 import (
    IntegrationServiceNowSyncConfig139772721534496,
)
from datadog_api_client_case_management.v2.model.integration_service_now_sync_config_priority import (
    IntegrationServiceNowSyncConfigPriority,
)
from datadog_api_client_case_management.v2.model.jsonapi_error_item import JSONAPIErrorItem
from datadog_api_client_case_management.v2.model.jsonapi_error_item_source import JSONAPIErrorItemSource
from datadog_api_client_case_management.v2.model.jsonapi_error_response import JSONAPIErrorResponse
from datadog_api_client_case_management.v2.model.jira_issue import JiraIssue
from datadog_api_client_case_management.v2.model.jira_issue_create_attributes import JiraIssueCreateAttributes
from datadog_api_client_case_management.v2.model.jira_issue_create_data import JiraIssueCreateData
from datadog_api_client_case_management.v2.model.jira_issue_create_request import JiraIssueCreateRequest
from datadog_api_client_case_management.v2.model.jira_issue_link_attributes import JiraIssueLinkAttributes
from datadog_api_client_case_management.v2.model.jira_issue_link_data import JiraIssueLinkData
from datadog_api_client_case_management.v2.model.jira_issue_link_request import JiraIssueLinkRequest
from datadog_api_client_case_management.v2.model.jira_issue_resource_type import JiraIssueResourceType
from datadog_api_client_case_management.v2.model.jira_issue_result import JiraIssueResult
from datadog_api_client_case_management.v2.model.maintenance_window import MaintenanceWindow
from datadog_api_client_case_management.v2.model.maintenance_window_attributes import MaintenanceWindowAttributes
from datadog_api_client_case_management.v2.model.maintenance_window_create import MaintenanceWindowCreate
from datadog_api_client_case_management.v2.model.maintenance_window_create_attributes import (
    MaintenanceWindowCreateAttributes,
)
from datadog_api_client_case_management.v2.model.maintenance_window_create_request import MaintenanceWindowCreateRequest
from datadog_api_client_case_management.v2.model.maintenance_window_resource_type import MaintenanceWindowResourceType
from datadog_api_client_case_management.v2.model.maintenance_window_response import MaintenanceWindowResponse
from datadog_api_client_case_management.v2.model.maintenance_window_update import MaintenanceWindowUpdate
from datadog_api_client_case_management.v2.model.maintenance_window_update_attributes import (
    MaintenanceWindowUpdateAttributes,
)
from datadog_api_client_case_management.v2.model.maintenance_window_update_request import MaintenanceWindowUpdateRequest
from datadog_api_client_case_management.v2.model.maintenance_windows_response import MaintenanceWindowsResponse
from datadog_api_client_case_management.v2.model.nullable_user_relationship import NullableUserRelationship
from datadog_api_client_case_management.v2.model.nullable_user_relationship_data import NullableUserRelationshipData
from datadog_api_client_case_management.v2.model.project import Project
from datadog_api_client_case_management.v2.model.project_attributes import ProjectAttributes
from datadog_api_client_case_management.v2.model.project_columns_config import ProjectColumnsConfig
from datadog_api_client_case_management.v2.model.project_columns_config_columns_items import (
    ProjectColumnsConfigColumnsItems,
)
from datadog_api_client_case_management.v2.model.project_columns_config_columns_items_sort import (
    ProjectColumnsConfigColumnsItemsSort,
)
from datadog_api_client_case_management.v2.model.project_create import ProjectCreate
from datadog_api_client_case_management.v2.model.project_create_attributes import ProjectCreateAttributes
from datadog_api_client_case_management.v2.model.project_create_request import ProjectCreateRequest
from datadog_api_client_case_management.v2.model.project_favorite import ProjectFavorite
from datadog_api_client_case_management.v2.model.project_favorite_resource_type import ProjectFavoriteResourceType
from datadog_api_client_case_management.v2.model.project_favorites_response import ProjectFavoritesResponse
from datadog_api_client_case_management.v2.model.project_notification_settings import ProjectNotificationSettings
from datadog_api_client_case_management.v2.model.project_relationship import ProjectRelationship
from datadog_api_client_case_management.v2.model.project_relationship_data import ProjectRelationshipData
from datadog_api_client_case_management.v2.model.project_relationships import ProjectRelationships
from datadog_api_client_case_management.v2.model.project_resource_type import ProjectResourceType
from datadog_api_client_case_management.v2.model.project_response import ProjectResponse
from datadog_api_client_case_management.v2.model.project_settings import ProjectSettings
from datadog_api_client_case_management.v2.model.project_update import ProjectUpdate
from datadog_api_client_case_management.v2.model.project_update_attributes import ProjectUpdateAttributes
from datadog_api_client_case_management.v2.model.project_update_request import ProjectUpdateRequest
from datadog_api_client_case_management.v2.model.projects_response import ProjectsResponse
from datadog_api_client_case_management.v2.model.relationship_to_incident_request import RelationshipToIncidentRequest
from datadog_api_client_case_management.v2.model.relationship_to_team_link_data import RelationshipToTeamLinkData
from datadog_api_client_case_management.v2.model.relationship_to_team_links import RelationshipToTeamLinks
from datadog_api_client_case_management.v2.model.service_now_ticket import ServiceNowTicket
from datadog_api_client_case_management.v2.model.service_now_ticket_create_attributes import (
    ServiceNowTicketCreateAttributes,
)
from datadog_api_client_case_management.v2.model.service_now_ticket_create_data import ServiceNowTicketCreateData
from datadog_api_client_case_management.v2.model.service_now_ticket_create_request import ServiceNowTicketCreateRequest
from datadog_api_client_case_management.v2.model.service_now_ticket_resource_type import ServiceNowTicketResourceType
from datadog_api_client_case_management.v2.model.service_now_ticket_result import ServiceNowTicketResult
from datadog_api_client_case_management.v2.model.sync_property import SyncProperty
from datadog_api_client_case_management.v2.model.sync_property_with_mapping import SyncPropertyWithMapping
from datadog_api_client_case_management.v2.model.team_link_type import TeamLinkType
from datadog_api_client_case_management.v2.model.team_relationships_links import TeamRelationshipsLinks
from datadog_api_client_case_management.v2.model.timeline_cell import TimelineCell
from datadog_api_client_case_management.v2.model.timeline_cell_author import TimelineCellAuthor
from datadog_api_client_case_management.v2.model.timeline_cell_author_user import TimelineCellAuthorUser
from datadog_api_client_case_management.v2.model.timeline_cell_author_user_content import TimelineCellAuthorUserContent
from datadog_api_client_case_management.v2.model.timeline_cell_author_user_type import TimelineCellAuthorUserType
from datadog_api_client_case_management.v2.model.timeline_cell_content import TimelineCellContent
from datadog_api_client_case_management.v2.model.timeline_cell_content_comment import TimelineCellContentComment
from datadog_api_client_case_management.v2.model.timeline_cell_resource import TimelineCellResource
from datadog_api_client_case_management.v2.model.timeline_cell_resource_type import TimelineCellResourceType
from datadog_api_client_case_management.v2.model.timeline_cell_type import TimelineCellType
from datadog_api_client_case_management.v2.model.timeline_response import TimelineResponse
from datadog_api_client_case_management.v2.model.user_relationship_data import UserRelationshipData
from datadog_api_client_case_management.v2.model.user_resource_type import UserResourceType
from datadog_api_client_case_management.v2.model.users_relationship import UsersRelationship

__all__ = [
    "APIErrorResponse",
    "AnyValue",
    "AnyValueItem",
    "AnyValueObject",
    "AutoCloseInactiveCases",
    "AutoTransitionAssignedCases",
    "AutomationRule",
    "AutomationRuleAction",
    "AutomationRuleActionData",
    "AutomationRuleActionType",
    "AutomationRuleAttributes",
    "AutomationRuleCreate",
    "AutomationRuleCreateAttributes",
    "AutomationRuleCreateRequest",
    "AutomationRuleRelationships",
    "AutomationRuleResponse",
    "AutomationRuleTrigger",
    "AutomationRuleTriggerData",
    "AutomationRuleTriggerType",
    "AutomationRuleUpdate",
    "AutomationRuleUpdateRequest",
    "AutomationRulesResponse",
    "Case",
    "Case3rdPartyTicketStatus",
    "CaseAggregateGroup",
    "CaseAggregateGroupBy",
    "CaseAggregateRequest",
    "CaseAggregateRequestAttributes",
    "CaseAggregateRequestData",
    "CaseAggregateResourceType",
    "CaseAggregateResponse",
    "CaseAggregateResponseAttributes",
    "CaseAggregateResponseData",
    "CaseAssign",
    "CaseAssignAttributes",
    "CaseAssignRequest",
    "CaseAttributes",
    "CaseAutomationRuleResourceType",
    "CaseAutomationRuleState",
    "CaseBulkActionType",
    "CaseBulkResourceType",
    "CaseBulkUpdateRequest",
    "CaseBulkUpdateRequestAttributes",
    "CaseBulkUpdateRequestData",
    "CaseComment",
    "CaseCommentAttributes",
    "CaseCommentRequest",
    "CaseCountGroup",
    "CaseCountGroupValue",
    "CaseCountResponse",
    "CaseCountResponseAttributes",
    "CaseCountResponseData",
    "CaseCreate",
    "CaseCreateAttributes",
    "CaseCreateRelationships",
    "CaseCreateRequest",
    "CaseEmpty",
    "CaseEmptyRequest",
    "CaseInsight",
    "CaseInsightType",
    "CaseInsightsAttributes",
    "CaseInsightsData",
    "CaseInsightsRequest",
    "CaseInvestigationNotebookCreateData",
    "CaseInvestigationNotebookCreateRequest",
    "CaseInvestigationNotebookResourceType",
    "CaseLink",
    "CaseLinkAttributes",
    "CaseLinkCreate",
    "CaseLinkCreateRequest",
    "CaseLinkResourceType",
    "CaseLinkResponse",
    "CaseLinksResponse",
    "CaseNotificationRule",
    "CaseNotificationRuleAttributes",
    "CaseNotificationRuleCreate",
    "CaseNotificationRuleCreateAttributes",
    "CaseNotificationRuleCreateRequest",
    "CaseNotificationRuleRecipient",
    "CaseNotificationRuleRecipientData",
    "CaseNotificationRuleResourceType",
    "CaseNotificationRuleResponse",
    "CaseNotificationRuleTrigger",
    "CaseNotificationRuleTriggerData",
    "CaseNotificationRuleUpdate",
    "CaseNotificationRuleUpdateRequest",
    "CaseNotificationRulesResponse",
    "CaseObjectAttributes",
    "CasePriority",
    "CaseRelationships",
    "CaseResourceType",
    "CaseResponse",
    "CaseSortableField",
    "CaseStatus",
    "CaseStatusGroup",
    "CaseType",
    "CaseTypeCreate",
    "CaseTypeCreateRequest",
    "CaseTypeResource",
    "CaseTypeResourceAttributes",
    "CaseTypeResourceType",
    "CaseTypeResponse",
    "CaseTypeUpdate",
    "CaseTypeUpdateRequest",
    "CaseTypesResponse",
    "CaseUpdateAttributes",
    "CaseUpdateAttributesAttributes",
    "CaseUpdateAttributesRequest",
    "CaseUpdateComment",
    "CaseUpdateCommentAttributes",
    "CaseUpdateCommentRequest",
    "CaseUpdateCustomAttribute",
    "CaseUpdateCustomAttributeRequest",
    "CaseUpdateDescription",
    "CaseUpdateDescriptionAttributes",
    "CaseUpdateDescriptionRequest",
    "CaseUpdateDueDate",
    "CaseUpdateDueDateAttributes",
    "CaseUpdateDueDateRequest",
    "CaseUpdatePriority",
    "CaseUpdatePriorityAttributes",
    "CaseUpdatePriorityRequest",
    "CaseUpdateResolvedReason",
    "CaseUpdateResolvedReasonAttributes",
    "CaseUpdateResolvedReasonRequest",
    "CaseUpdateStatus",
    "CaseUpdateStatusAttributes",
    "CaseUpdateStatusRequest",
    "CaseUpdateTitle",
    "CaseUpdateTitleAttributes",
    "CaseUpdateTitleRequest",
    "CaseView",
    "CaseViewAttributes",
    "CaseViewCreate",
    "CaseViewCreateAttributes",
    "CaseViewCreateRequest",
    "CaseViewRelationships",
    "CaseViewResourceType",
    "CaseViewResponse",
    "CaseViewUpdate",
    "CaseViewUpdateAttributes",
    "CaseViewUpdateRequest",
    "CaseViewsResponse",
    "CaseWatcher",
    "CaseWatcherRelationships",
    "CaseWatcherResourceType",
    "CaseWatcherUserRelationship",
    "CaseWatchersResponse",
    "CasesResponse",
    "CasesResponseMeta",
    "CasesResponseMetaPagination",
    "ChangeRequestBranchCreateAttributes",
    "ChangeRequestBranchCreateData",
    "ChangeRequestBranchCreateRequest",
    "ChangeRequestBranchResourceType",
    "ChangeRequestChangeType",
    "ChangeRequestCreateAttributes",
    "ChangeRequestCreateData",
    "ChangeRequestCreateRequest",
    "ChangeRequestDecisionCreateAttributes",
    "ChangeRequestDecisionCreateItem",
    "ChangeRequestDecisionCreateRelationships",
    "ChangeRequestDecisionRelationshipData",
    "ChangeRequestDecisionRelationships",
    "ChangeRequestDecisionResourceType",
    "ChangeRequestDecisionResponseAttributes",
    "ChangeRequestDecisionStatusType",
    "ChangeRequestDecisionUpdateData",
    "ChangeRequestDecisionUpdateDataAttributes",
    "ChangeRequestDecisionUpdateDataRelationships",
    "ChangeRequestDecisionUpdateRequest",
    "ChangeRequestDecisionsRelationship",
    "ChangeRequestIncludedDecision",
    "ChangeRequestIncludedItem",
    "ChangeRequestIncludedUser",
    "ChangeRequestIncludedUserAttributes",
    "ChangeRequestObjectAttributes",
    "ChangeRequestRelationships",
    "ChangeRequestResourceType",
    "ChangeRequestResponse",
    "ChangeRequestResponseAttributes",
    "ChangeRequestResponseData",
    "ChangeRequestRiskLevel",
    "ChangeRequestUpdateAttributes",
    "ChangeRequestUpdateData",
    "ChangeRequestUpdateRelationships",
    "ChangeRequestUpdateRequest",
    "ChangeRequestUserRelationship",
    "ChangeRequestUserRelationshipData",
    "CustomAttributeConfig",
    "CustomAttributeConfigAttributesCreate",
    "CustomAttributeConfigCreate",
    "CustomAttributeConfigCreateRequest",
    "CustomAttributeConfigResourceAttributes",
    "CustomAttributeConfigResourceType",
    "CustomAttributeConfigResponse",
    "CustomAttributeConfigUpdate",
    "CustomAttributeConfigUpdateAttributes",
    "CustomAttributeConfigUpdateRequest",
    "CustomAttributeConfigsResponse",
    "CustomAttributeSelectOption",
    "CustomAttributeType",
    "CustomAttributeTypeData",
    "CustomAttributeValue",
    "CustomAttributeValuesUnion",
    "IncidentRelationshipData",
    "IncidentResourceType",
    "IntegrationIncident",
    "IntegrationIncidentFieldMappingsItems",
    "IntegrationIncidentSeverityConfig",
    "IntegrationJira",
    "IntegrationJiraAutoCreation",
    "IntegrationJiraMetadata",
    "IntegrationJiraSync",
    "IntegrationJiraSyncDueDate",
    "IntegrationJiraSyncProperties",
    "IntegrationJiraSyncPropertiesCustomFieldsAdditionalProperties",
    "IntegrationMonitor",
    "IntegrationOnCall",
    "IntegrationOnCallEscalationQueriesItems",
    "IntegrationOnCallEscalationQueriesItemsTarget",
    "IntegrationServiceNow",
    "IntegrationServiceNowAutoCreation",
    "IntegrationServiceNowSyncConfig",
    "IntegrationServiceNowSyncConfig139772721534496",
    "IntegrationServiceNowSyncConfigPriority",
    "JSONAPIErrorItem",
    "JSONAPIErrorItemSource",
    "JSONAPIErrorResponse",
    "JiraIssue",
    "JiraIssueCreateAttributes",
    "JiraIssueCreateData",
    "JiraIssueCreateRequest",
    "JiraIssueLinkAttributes",
    "JiraIssueLinkData",
    "JiraIssueLinkRequest",
    "JiraIssueResourceType",
    "JiraIssueResult",
    "MaintenanceWindow",
    "MaintenanceWindowAttributes",
    "MaintenanceWindowCreate",
    "MaintenanceWindowCreateAttributes",
    "MaintenanceWindowCreateRequest",
    "MaintenanceWindowResourceType",
    "MaintenanceWindowResponse",
    "MaintenanceWindowUpdate",
    "MaintenanceWindowUpdateAttributes",
    "MaintenanceWindowUpdateRequest",
    "MaintenanceWindowsResponse",
    "NullableUserRelationship",
    "NullableUserRelationshipData",
    "Project",
    "ProjectAttributes",
    "ProjectColumnsConfig",
    "ProjectColumnsConfigColumnsItems",
    "ProjectColumnsConfigColumnsItemsSort",
    "ProjectCreate",
    "ProjectCreateAttributes",
    "ProjectCreateRequest",
    "ProjectFavorite",
    "ProjectFavoriteResourceType",
    "ProjectFavoritesResponse",
    "ProjectNotificationSettings",
    "ProjectRelationship",
    "ProjectRelationshipData",
    "ProjectRelationships",
    "ProjectResourceType",
    "ProjectResponse",
    "ProjectSettings",
    "ProjectUpdate",
    "ProjectUpdateAttributes",
    "ProjectUpdateRequest",
    "ProjectsResponse",
    "RelationshipToIncidentRequest",
    "RelationshipToTeamLinkData",
    "RelationshipToTeamLinks",
    "ServiceNowTicket",
    "ServiceNowTicketCreateAttributes",
    "ServiceNowTicketCreateData",
    "ServiceNowTicketCreateRequest",
    "ServiceNowTicketResourceType",
    "ServiceNowTicketResult",
    "SyncProperty",
    "SyncPropertyWithMapping",
    "TeamLinkType",
    "TeamRelationshipsLinks",
    "TimelineCell",
    "TimelineCellAuthor",
    "TimelineCellAuthorUser",
    "TimelineCellAuthorUserContent",
    "TimelineCellAuthorUserType",
    "TimelineCellContent",
    "TimelineCellContentComment",
    "TimelineCellResource",
    "TimelineCellResourceType",
    "TimelineCellType",
    "TimelineResponse",
    "UserRelationshipData",
    "UserResourceType",
    "UsersRelationship",
]
