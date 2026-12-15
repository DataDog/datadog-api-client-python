from datadog_api_client_error_tracking.v2.model.api_error_response import APIErrorResponse
from datadog_api_client_error_tracking.v2.model.case_priority import CasePriority
from datadog_api_client_error_tracking.v2.model.case_status import CaseStatus
from datadog_api_client_error_tracking.v2.model.case_status_group import CaseStatusGroup
from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_source import ErrorTrackingIngestionSource
from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_summary import ErrorTrackingIngestionSummary
from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_summary_attributes import (
    ErrorTrackingIngestionSummaryAttributes,
)
from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_summary_response import (
    ErrorTrackingIngestionSummaryResponse,
)
from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_summary_type import (
    ErrorTrackingIngestionSummaryType,
)
from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_top import ErrorTrackingIngestionTop
from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_top_value import ErrorTrackingIngestionTopValue
from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason import ErrorTrackingSkipReason
from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_attributes import (
    ErrorTrackingSkipReasonAttributes,
)
from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_explanation import (
    ErrorTrackingSkipReasonExplanation,
)
from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_explanations import (
    ErrorTrackingSkipReasonExplanations,
)
from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_link import ErrorTrackingSkipReasonLink
from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_managed_in import (
    ErrorTrackingSkipReasonManagedIn,
)
from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_severity import (
    ErrorTrackingSkipReasonSeverity,
)
from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_type import ErrorTrackingSkipReasonType
from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reasons_response import (
    ErrorTrackingSkipReasonsResponse,
)
from datadog_api_client_error_tracking.v2.model.error_tracking_skipped_errors import ErrorTrackingSkippedErrors
from datadog_api_client_error_tracking.v2.model.error_tracking_tracked_errors import ErrorTrackingTrackedErrors
from datadog_api_client_error_tracking.v2.model.get_issue_include_query_parameter_item import (
    GetIssueIncludeQueryParameterItem,
)
from datadog_api_client_error_tracking.v2.model.issue import Issue
from datadog_api_client_error_tracking.v2.model.issue_add_team_owner_request import IssueAddTeamOwnerRequest
from datadog_api_client_error_tracking.v2.model.issue_add_team_owner_request_data import IssueAddTeamOwnerRequestData
from datadog_api_client_error_tracking.v2.model.issue_assignee_relationship import IssueAssigneeRelationship
from datadog_api_client_error_tracking.v2.model.issue_attributes import IssueAttributes
from datadog_api_client_error_tracking.v2.model.issue_bits_investigation_reference import (
    IssueBitsInvestigationReference,
)
from datadog_api_client_error_tracking.v2.model.issue_bits_investigation_relationship import (
    IssueBitsInvestigationRelationship,
)
from datadog_api_client_error_tracking.v2.model.issue_bits_investigation_type import IssueBitsInvestigationType
from datadog_api_client_error_tracking.v2.model.issue_case import IssueCase
from datadog_api_client_error_tracking.v2.model.issue_case_attributes import IssueCaseAttributes
from datadog_api_client_error_tracking.v2.model.issue_case_insight import IssueCaseInsight
from datadog_api_client_error_tracking.v2.model.issue_case_jira_issue import IssueCaseJiraIssue
from datadog_api_client_error_tracking.v2.model.issue_case_jira_issue_result import IssueCaseJiraIssueResult
from datadog_api_client_error_tracking.v2.model.issue_case_linear_issue import IssueCaseLinearIssue
from datadog_api_client_error_tracking.v2.model.issue_case_linear_issue_result import IssueCaseLinearIssueResult
from datadog_api_client_error_tracking.v2.model.issue_case_reference import IssueCaseReference
from datadog_api_client_error_tracking.v2.model.issue_case_relationship import IssueCaseRelationship
from datadog_api_client_error_tracking.v2.model.issue_case_relationships import IssueCaseRelationships
from datadog_api_client_error_tracking.v2.model.issue_case_resource_type import IssueCaseResourceType
from datadog_api_client_error_tracking.v2.model.issue_impact import IssueImpact
from datadog_api_client_error_tracking.v2.model.issue_impact_account import IssueImpactAccount
from datadog_api_client_error_tracking.v2.model.issue_impact_accounts import IssueImpactAccounts
from datadog_api_client_error_tracking.v2.model.issue_impact_attributes import IssueImpactAttributes
from datadog_api_client_error_tracking.v2.model.issue_impact_endpoint import IssueImpactEndpoint
from datadog_api_client_error_tracking.v2.model.issue_impact_endpoints import IssueImpactEndpoints
from datadog_api_client_error_tracking.v2.model.issue_impact_error_counts import IssueImpactErrorCounts
from datadog_api_client_error_tracking.v2.model.issue_impact_response import IssueImpactResponse
from datadog_api_client_error_tracking.v2.model.issue_impact_session import IssueImpactSession
from datadog_api_client_error_tracking.v2.model.issue_impact_sessions import IssueImpactSessions
from datadog_api_client_error_tracking.v2.model.issue_impact_type import IssueImpactType
from datadog_api_client_error_tracking.v2.model.issue_impact_user import IssueImpactUser
from datadog_api_client_error_tracking.v2.model.issue_impact_users import IssueImpactUsers
from datadog_api_client_error_tracking.v2.model.issue_impact_view import IssueImpactView
from datadog_api_client_error_tracking.v2.model.issue_impact_view_counts import IssueImpactViewCounts
from datadog_api_client_error_tracking.v2.model.issue_impact_views import IssueImpactViews
from datadog_api_client_error_tracking.v2.model.issue_included import IssueIncluded
from datadog_api_client_error_tracking.v2.model.issue_language import IssueLanguage
from datadog_api_client_error_tracking.v2.model.issue_lifecycle_event_reference import IssueLifecycleEventReference
from datadog_api_client_error_tracking.v2.model.issue_lifecycle_event_type import IssueLifecycleEventType
from datadog_api_client_error_tracking.v2.model.issue_lifecycle_relationship import IssueLifecycleRelationship
from datadog_api_client_error_tracking.v2.model.issue_platform import IssuePlatform
from datadog_api_client_error_tracking.v2.model.issue_pull_request import IssuePullRequest
from datadog_api_client_error_tracking.v2.model.issue_pull_request_attributes import IssuePullRequestAttributes
from datadog_api_client_error_tracking.v2.model.issue_pull_request_reason import IssuePullRequestReason
from datadog_api_client_error_tracking.v2.model.issue_pull_request_reference import IssuePullRequestReference
from datadog_api_client_error_tracking.v2.model.issue_pull_request_type import IssuePullRequestType
from datadog_api_client_error_tracking.v2.model.issue_pull_requests_relationship import IssuePullRequestsRelationship
from datadog_api_client_error_tracking.v2.model.issue_reference import IssueReference
from datadog_api_client_error_tracking.v2.model.issue_regression import IssueRegression
from datadog_api_client_error_tracking.v2.model.issue_relationships import IssueRelationships
from datadog_api_client_error_tracking.v2.model.issue_response import IssueResponse
from datadog_api_client_error_tracking.v2.model.issue_sample import IssueSample
from datadog_api_client_error_tracking.v2.model.issue_sample_attributes import IssueSampleAttributes
from datadog_api_client_error_tracking.v2.model.issue_sample_bias import IssueSampleBias
from datadog_api_client_error_tracking.v2.model.issue_sample_code_snippet import IssueSampleCodeSnippet
from datadog_api_client_error_tracking.v2.model.issue_sample_data_source import IssueSampleDataSource
from datadog_api_client_error_tracking.v2.model.issue_sample_error_stack import IssueSampleErrorStack
from datadog_api_client_error_tracking.v2.model.issue_sample_event import IssueSampleEvent
from datadog_api_client_error_tracking.v2.model.issue_sample_frame_link import IssueSampleFrameLink
from datadog_api_client_error_tracking.v2.model.issue_sample_git_file_location import IssueSampleGitFileLocation
from datadog_api_client_error_tracking.v2.model.issue_sample_reference import IssueSampleReference
from datadog_api_client_error_tracking.v2.model.issue_sample_stack_frame import IssueSampleStackFrame
from datadog_api_client_error_tracking.v2.model.issue_sample_type import IssueSampleType
from datadog_api_client_error_tracking.v2.model.issue_samples_relationship import IssueSamplesRelationship
from datadog_api_client_error_tracking.v2.model.issue_snooze_request import IssueSnoozeRequest
from datadog_api_client_error_tracking.v2.model.issue_snooze_request_data import IssueSnoozeRequestData
from datadog_api_client_error_tracking.v2.model.issue_snooze_request_data_attributes import (
    IssueSnoozeRequestDataAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_snooze_request_data_type import IssueSnoozeRequestDataType
from datadog_api_client_error_tracking.v2.model.issue_state import IssueState
from datadog_api_client_error_tracking.v2.model.issue_state_change import IssueStateChange
from datadog_api_client_error_tracking.v2.model.issue_state_change_attributes import IssueStateChangeAttributes
from datadog_api_client_error_tracking.v2.model.issue_state_change_author_relationship import (
    IssueStateChangeAuthorRelationship,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_assignment_attributes import (
    IssueStateChangeByAssignmentAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_assignment_reason import (
    IssueStateChangeByAssignmentReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_naive_attributes import (
    IssueStateChangeByAutoResolveNaiveAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_naive_reason import (
    IssueStateChangeByAutoResolveNaiveReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_undetected_recommendations_attributes import (
    IssueStateChangeByAutoResolveUndetectedRecommendationsAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_undetected_recommendations_reason import (
    IssueStateChangeByAutoResolveUndetectedRecommendationsReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_version_aware_attributes import (
    IssueStateChangeByAutoResolveVersionAwareAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_version_aware_reason import (
    IssueStateChangeByAutoResolveVersionAwareReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_bits_error_tracking_attributes import (
    IssueStateChangeByBitsErrorTrackingAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_bits_error_tracking_reason import (
    IssueStateChangeByBitsErrorTrackingReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_case_creation_attributes import (
    IssueStateChangeByCaseCreationAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_case_creation_reason import (
    IssueStateChangeByCaseCreationReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_case_sync_attributes import (
    IssueStateChangeByCaseSyncAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_case_sync_reason import (
    IssueStateChangeByCaseSyncReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_issue_watch_attributes import (
    IssueStateChangeByIssueWatchAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_issue_watch_reason import (
    IssueStateChangeByIssueWatchReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_public_api_attributes import (
    IssueStateChangeByPublicApiAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_public_api_reason import (
    IssueStateChangeByPublicApiReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_pull_request_link_attributes import (
    IssueStateChangeByPullRequestLinkAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_pull_request_link_reason import (
    IssueStateChangeByPullRequestLinkReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_regression_naive_attributes import (
    IssueStateChangeByRegressionNaiveAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_regression_naive_reason import (
    IssueStateChangeByRegressionNaiveReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_regression_version_aware_attributes import (
    IssueStateChangeByRegressionVersionAwareAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_regression_version_aware_reason import (
    IssueStateChangeByRegressionVersionAwareReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_unknown_attributes import (
    IssueStateChangeByUnknownAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_unknown_reason import (
    IssueStateChangeByUnknownReason,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_user_attributes import (
    IssueStateChangeByUserAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_by_user_reason import IssueStateChangeByUserReason
from datadog_api_client_error_tracking.v2.model.issue_state_change_pull_request import IssueStateChangePullRequest
from datadog_api_client_error_tracking.v2.model.issue_state_change_pull_request_event import (
    IssueStateChangePullRequestEvent,
)
from datadog_api_client_error_tracking.v2.model.issue_state_change_regression import IssueStateChangeRegression
from datadog_api_client_error_tracking.v2.model.issue_state_change_relationships import IssueStateChangeRelationships
from datadog_api_client_error_tracking.v2.model.issue_state_change_type import IssueStateChangeType
from datadog_api_client_error_tracking.v2.model.issue_state_change_watch_condition import IssueStateChangeWatchCondition
from datadog_api_client_error_tracking.v2.model.issue_state_change_watch_condition_kind import (
    IssueStateChangeWatchConditionKind,
)
from datadog_api_client_error_tracking.v2.model.issue_team import IssueTeam
from datadog_api_client_error_tracking.v2.model.issue_team_attributes import IssueTeamAttributes
from datadog_api_client_error_tracking.v2.model.issue_team_owners_relationship import IssueTeamOwnersRelationship
from datadog_api_client_error_tracking.v2.model.issue_team_ownership_reason import IssueTeamOwnershipReason
from datadog_api_client_error_tracking.v2.model.issue_team_reference import IssueTeamReference
from datadog_api_client_error_tracking.v2.model.issue_team_reference_meta import IssueTeamReferenceMeta
from datadog_api_client_error_tracking.v2.model.issue_team_type import IssueTeamType
from datadog_api_client_error_tracking.v2.model.issue_type import IssueType
from datadog_api_client_error_tracking.v2.model.issue_update_assignee_request import IssueUpdateAssigneeRequest
from datadog_api_client_error_tracking.v2.model.issue_update_assignee_request_data import IssueUpdateAssigneeRequestData
from datadog_api_client_error_tracking.v2.model.issue_update_assignee_request_data_type import (
    IssueUpdateAssigneeRequestDataType,
)
from datadog_api_client_error_tracking.v2.model.issue_update_state_request import IssueUpdateStateRequest
from datadog_api_client_error_tracking.v2.model.issue_update_state_request_data import IssueUpdateStateRequestData
from datadog_api_client_error_tracking.v2.model.issue_update_state_request_data_attributes import (
    IssueUpdateStateRequestDataAttributes,
)
from datadog_api_client_error_tracking.v2.model.issue_update_state_request_data_type import (
    IssueUpdateStateRequestDataType,
)
from datadog_api_client_error_tracking.v2.model.issue_user import IssueUser
from datadog_api_client_error_tracking.v2.model.issue_user_attributes import IssueUserAttributes
from datadog_api_client_error_tracking.v2.model.issue_user_reference import IssueUserReference
from datadog_api_client_error_tracking.v2.model.issue_user_type import IssueUserType
from datadog_api_client_error_tracking.v2.model.issue_watch import IssueWatch
from datadog_api_client_error_tracking.v2.model.issue_watch_action import IssueWatchAction
from datadog_api_client_error_tracking.v2.model.issue_watch_action_kind import IssueWatchActionKind
from datadog_api_client_error_tracking.v2.model.issue_watch_attributes import IssueWatchAttributes
from datadog_api_client_error_tracking.v2.model.issue_watch_condition import IssueWatchCondition
from datadog_api_client_error_tracking.v2.model.issue_watch_condition_kind import IssueWatchConditionKind
from datadog_api_client_error_tracking.v2.model.issue_watch_reference import IssueWatchReference
from datadog_api_client_error_tracking.v2.model.issue_watch_status import IssueWatchStatus
from datadog_api_client_error_tracking.v2.model.issue_watch_type import IssueWatchType
from datadog_api_client_error_tracking.v2.model.issue_watches_relationship import IssueWatchesRelationship
from datadog_api_client_error_tracking.v2.model.issues_search_request import IssuesSearchRequest
from datadog_api_client_error_tracking.v2.model.issues_search_request_data import IssuesSearchRequestData
from datadog_api_client_error_tracking.v2.model.issues_search_request_data_attributes import (
    IssuesSearchRequestDataAttributes,
)
from datadog_api_client_error_tracking.v2.model.issues_search_request_data_attributes_order_by import (
    IssuesSearchRequestDataAttributesOrderBy,
)
from datadog_api_client_error_tracking.v2.model.issues_search_request_data_attributes_persona import (
    IssuesSearchRequestDataAttributesPersona,
)
from datadog_api_client_error_tracking.v2.model.issues_search_request_data_attributes_track import (
    IssuesSearchRequestDataAttributesTrack,
)
from datadog_api_client_error_tracking.v2.model.issues_search_request_data_type import IssuesSearchRequestDataType
from datadog_api_client_error_tracking.v2.model.issues_search_response import IssuesSearchResponse
from datadog_api_client_error_tracking.v2.model.issues_search_result import IssuesSearchResult
from datadog_api_client_error_tracking.v2.model.issues_search_result_attributes import IssuesSearchResultAttributes
from datadog_api_client_error_tracking.v2.model.issues_search_result_included import IssuesSearchResultIncluded
from datadog_api_client_error_tracking.v2.model.issues_search_result_issue_relationship import (
    IssuesSearchResultIssueRelationship,
)
from datadog_api_client_error_tracking.v2.model.issues_search_result_relationships import (
    IssuesSearchResultRelationships,
)
from datadog_api_client_error_tracking.v2.model.issues_search_result_type import IssuesSearchResultType
from datadog_api_client_error_tracking.v2.model.jsonapi_error_item import JSONAPIErrorItem
from datadog_api_client_error_tracking.v2.model.jsonapi_error_item_source import JSONAPIErrorItemSource
from datadog_api_client_error_tracking.v2.model.jsonapi_error_response import JSONAPIErrorResponse
from datadog_api_client_error_tracking.v2.model.nullable_user_relationship import NullableUserRelationship
from datadog_api_client_error_tracking.v2.model.nullable_user_relationship_data import NullableUserRelationshipData
from datadog_api_client_error_tracking.v2.model.project_relationship import ProjectRelationship
from datadog_api_client_error_tracking.v2.model.project_relationship_data import ProjectRelationshipData
from datadog_api_client_error_tracking.v2.model.project_resource_type import ProjectResourceType
from datadog_api_client_error_tracking.v2.model.search_issues_include_query_parameter_item import (
    SearchIssuesIncludeQueryParameterItem,
)
from datadog_api_client_error_tracking.v2.model.user_resource_type import UserResourceType

__all__ = [
    "APIErrorResponse",
    "CasePriority",
    "CaseStatus",
    "CaseStatusGroup",
    "ErrorTrackingIngestionSource",
    "ErrorTrackingIngestionSummary",
    "ErrorTrackingIngestionSummaryAttributes",
    "ErrorTrackingIngestionSummaryResponse",
    "ErrorTrackingIngestionSummaryType",
    "ErrorTrackingIngestionTop",
    "ErrorTrackingIngestionTopValue",
    "ErrorTrackingSkipReason",
    "ErrorTrackingSkipReasonAttributes",
    "ErrorTrackingSkipReasonExplanation",
    "ErrorTrackingSkipReasonExplanations",
    "ErrorTrackingSkipReasonLink",
    "ErrorTrackingSkipReasonManagedIn",
    "ErrorTrackingSkipReasonSeverity",
    "ErrorTrackingSkipReasonType",
    "ErrorTrackingSkipReasonsResponse",
    "ErrorTrackingSkippedErrors",
    "ErrorTrackingTrackedErrors",
    "GetIssueIncludeQueryParameterItem",
    "Issue",
    "IssueAddTeamOwnerRequest",
    "IssueAddTeamOwnerRequestData",
    "IssueAssigneeRelationship",
    "IssueAttributes",
    "IssueBitsInvestigationReference",
    "IssueBitsInvestigationRelationship",
    "IssueBitsInvestigationType",
    "IssueCase",
    "IssueCaseAttributes",
    "IssueCaseInsight",
    "IssueCaseJiraIssue",
    "IssueCaseJiraIssueResult",
    "IssueCaseLinearIssue",
    "IssueCaseLinearIssueResult",
    "IssueCaseReference",
    "IssueCaseRelationship",
    "IssueCaseRelationships",
    "IssueCaseResourceType",
    "IssueImpact",
    "IssueImpactAccount",
    "IssueImpactAccounts",
    "IssueImpactAttributes",
    "IssueImpactEndpoint",
    "IssueImpactEndpoints",
    "IssueImpactErrorCounts",
    "IssueImpactResponse",
    "IssueImpactSession",
    "IssueImpactSessions",
    "IssueImpactType",
    "IssueImpactUser",
    "IssueImpactUsers",
    "IssueImpactView",
    "IssueImpactViewCounts",
    "IssueImpactViews",
    "IssueIncluded",
    "IssueLanguage",
    "IssueLifecycleEventReference",
    "IssueLifecycleEventType",
    "IssueLifecycleRelationship",
    "IssuePlatform",
    "IssuePullRequest",
    "IssuePullRequestAttributes",
    "IssuePullRequestReason",
    "IssuePullRequestReference",
    "IssuePullRequestType",
    "IssuePullRequestsRelationship",
    "IssueReference",
    "IssueRegression",
    "IssueRelationships",
    "IssueResponse",
    "IssueSample",
    "IssueSampleAttributes",
    "IssueSampleBias",
    "IssueSampleCodeSnippet",
    "IssueSampleDataSource",
    "IssueSampleErrorStack",
    "IssueSampleEvent",
    "IssueSampleFrameLink",
    "IssueSampleGitFileLocation",
    "IssueSampleReference",
    "IssueSampleStackFrame",
    "IssueSampleType",
    "IssueSamplesRelationship",
    "IssueSnoozeRequest",
    "IssueSnoozeRequestData",
    "IssueSnoozeRequestDataAttributes",
    "IssueSnoozeRequestDataType",
    "IssueState",
    "IssueStateChange",
    "IssueStateChangeAttributes",
    "IssueStateChangeAuthorRelationship",
    "IssueStateChangeByAssignmentAttributes",
    "IssueStateChangeByAssignmentReason",
    "IssueStateChangeByAutoResolveNaiveAttributes",
    "IssueStateChangeByAutoResolveNaiveReason",
    "IssueStateChangeByAutoResolveUndetectedRecommendationsAttributes",
    "IssueStateChangeByAutoResolveUndetectedRecommendationsReason",
    "IssueStateChangeByAutoResolveVersionAwareAttributes",
    "IssueStateChangeByAutoResolveVersionAwareReason",
    "IssueStateChangeByBitsErrorTrackingAttributes",
    "IssueStateChangeByBitsErrorTrackingReason",
    "IssueStateChangeByCaseCreationAttributes",
    "IssueStateChangeByCaseCreationReason",
    "IssueStateChangeByCaseSyncAttributes",
    "IssueStateChangeByCaseSyncReason",
    "IssueStateChangeByIssueWatchAttributes",
    "IssueStateChangeByIssueWatchReason",
    "IssueStateChangeByPublicApiAttributes",
    "IssueStateChangeByPublicApiReason",
    "IssueStateChangeByPullRequestLinkAttributes",
    "IssueStateChangeByPullRequestLinkReason",
    "IssueStateChangeByRegressionNaiveAttributes",
    "IssueStateChangeByRegressionNaiveReason",
    "IssueStateChangeByRegressionVersionAwareAttributes",
    "IssueStateChangeByRegressionVersionAwareReason",
    "IssueStateChangeByUnknownAttributes",
    "IssueStateChangeByUnknownReason",
    "IssueStateChangeByUserAttributes",
    "IssueStateChangeByUserReason",
    "IssueStateChangePullRequest",
    "IssueStateChangePullRequestEvent",
    "IssueStateChangeRegression",
    "IssueStateChangeRelationships",
    "IssueStateChangeType",
    "IssueStateChangeWatchCondition",
    "IssueStateChangeWatchConditionKind",
    "IssueTeam",
    "IssueTeamAttributes",
    "IssueTeamOwnersRelationship",
    "IssueTeamOwnershipReason",
    "IssueTeamReference",
    "IssueTeamReferenceMeta",
    "IssueTeamType",
    "IssueType",
    "IssueUpdateAssigneeRequest",
    "IssueUpdateAssigneeRequestData",
    "IssueUpdateAssigneeRequestDataType",
    "IssueUpdateStateRequest",
    "IssueUpdateStateRequestData",
    "IssueUpdateStateRequestDataAttributes",
    "IssueUpdateStateRequestDataType",
    "IssueUser",
    "IssueUserAttributes",
    "IssueUserReference",
    "IssueUserType",
    "IssueWatch",
    "IssueWatchAction",
    "IssueWatchActionKind",
    "IssueWatchAttributes",
    "IssueWatchCondition",
    "IssueWatchConditionKind",
    "IssueWatchReference",
    "IssueWatchStatus",
    "IssueWatchType",
    "IssueWatchesRelationship",
    "IssuesSearchRequest",
    "IssuesSearchRequestData",
    "IssuesSearchRequestDataAttributes",
    "IssuesSearchRequestDataAttributesOrderBy",
    "IssuesSearchRequestDataAttributesPersona",
    "IssuesSearchRequestDataAttributesTrack",
    "IssuesSearchRequestDataType",
    "IssuesSearchResponse",
    "IssuesSearchResult",
    "IssuesSearchResultAttributes",
    "IssuesSearchResultIncluded",
    "IssuesSearchResultIssueRelationship",
    "IssuesSearchResultRelationships",
    "IssuesSearchResultType",
    "JSONAPIErrorItem",
    "JSONAPIErrorItemSource",
    "JSONAPIErrorResponse",
    "NullableUserRelationship",
    "NullableUserRelationshipData",
    "ProjectRelationship",
    "ProjectRelationshipData",
    "ProjectResourceType",
    "SearchIssuesIncludeQueryParameterItem",
    "UserResourceType",
]
