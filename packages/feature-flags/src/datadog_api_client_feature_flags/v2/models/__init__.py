from datadog_api_client_feature_flags.v2.model.api_error_response import APIErrorResponse
from datadog_api_client_feature_flags.v2.model.allocation import Allocation
from datadog_api_client_feature_flags.v2.model.allocation_data_request import AllocationDataRequest
from datadog_api_client_feature_flags.v2.model.allocation_data_response import AllocationDataResponse
from datadog_api_client_feature_flags.v2.model.allocation_data_type import AllocationDataType
from datadog_api_client_feature_flags.v2.model.allocation_exposure_guardrail_trigger import (
    AllocationExposureGuardrailTrigger,
)
from datadog_api_client_feature_flags.v2.model.allocation_exposure_rollout_step import AllocationExposureRolloutStep
from datadog_api_client_feature_flags.v2.model.allocation_exposure_schedule import AllocationExposureSchedule
from datadog_api_client_feature_flags.v2.model.allocation_exposure_schedule_data import AllocationExposureScheduleData
from datadog_api_client_feature_flags.v2.model.allocation_exposure_schedule_data_type import (
    AllocationExposureScheduleDataType,
)
from datadog_api_client_feature_flags.v2.model.allocation_exposure_schedule_response import (
    AllocationExposureScheduleResponse,
)
from datadog_api_client_feature_flags.v2.model.allocation_response import AllocationResponse
from datadog_api_client_feature_flags.v2.model.allocation_type import AllocationType
from datadog_api_client_feature_flags.v2.model.approve_flag_suggestion_attributes import ApproveFlagSuggestionAttributes
from datadog_api_client_feature_flags.v2.model.approve_flag_suggestion_data import ApproveFlagSuggestionData
from datadog_api_client_feature_flags.v2.model.approve_flag_suggestion_request import ApproveFlagSuggestionRequest
from datadog_api_client_feature_flags.v2.model.condition import Condition
from datadog_api_client_feature_flags.v2.model.condition_operator import ConditionOperator
from datadog_api_client_feature_flags.v2.model.condition_request import ConditionRequest
from datadog_api_client_feature_flags.v2.model.create_allocations_request import CreateAllocationsRequest
from datadog_api_client_feature_flags.v2.model.create_environment_attributes import CreateEnvironmentAttributes
from datadog_api_client_feature_flags.v2.model.create_environment_data import CreateEnvironmentData
from datadog_api_client_feature_flags.v2.model.create_environment_data_type import CreateEnvironmentDataType
from datadog_api_client_feature_flags.v2.model.create_environment_request import CreateEnvironmentRequest
from datadog_api_client_feature_flags.v2.model.create_feature_flag_attributes import CreateFeatureFlagAttributes
from datadog_api_client_feature_flags.v2.model.create_feature_flag_data import CreateFeatureFlagData
from datadog_api_client_feature_flags.v2.model.create_feature_flag_data_type import CreateFeatureFlagDataType
from datadog_api_client_feature_flags.v2.model.create_feature_flag_request import CreateFeatureFlagRequest
from datadog_api_client_feature_flags.v2.model.create_feature_flag_staleness_status import (
    CreateFeatureFlagStalenessStatus,
)
from datadog_api_client_feature_flags.v2.model.create_flag_suggestion_attributes import CreateFlagSuggestionAttributes
from datadog_api_client_feature_flags.v2.model.create_flag_suggestion_data import CreateFlagSuggestionData
from datadog_api_client_feature_flags.v2.model.create_flag_suggestion_request import CreateFlagSuggestionRequest
from datadog_api_client_feature_flags.v2.model.create_saved_filter_attributes import CreateSavedFilterAttributes
from datadog_api_client_feature_flags.v2.model.create_saved_filter_data import CreateSavedFilterData
from datadog_api_client_feature_flags.v2.model.create_saved_filter_request import CreateSavedFilterRequest
from datadog_api_client_feature_flags.v2.model.create_variant import CreateVariant
from datadog_api_client_feature_flags.v2.model.create_variant_data import CreateVariantData
from datadog_api_client_feature_flags.v2.model.create_variant_request import CreateVariantRequest
from datadog_api_client_feature_flags.v2.model.environment import Environment
from datadog_api_client_feature_flags.v2.model.environment_attributes import EnvironmentAttributes
from datadog_api_client_feature_flags.v2.model.environment_response import EnvironmentResponse
from datadog_api_client_feature_flags.v2.model.environment_subject_authorization_state import (
    EnvironmentSubjectAuthorizationState,
)
from datadog_api_client_feature_flags.v2.model.environments_pagination_meta import EnvironmentsPaginationMeta
from datadog_api_client_feature_flags.v2.model.environments_pagination_meta_page import EnvironmentsPaginationMetaPage
from datadog_api_client_feature_flags.v2.model.exposure_rollout_step_request import ExposureRolloutStepRequest
from datadog_api_client_feature_flags.v2.model.exposure_schedule_request import ExposureScheduleRequest
from datadog_api_client_feature_flags.v2.model.feature_flag import FeatureFlag
from datadog_api_client_feature_flags.v2.model.feature_flag_api_error_response import FeatureFlagAPIErrorResponse
from datadog_api_client_feature_flags.v2.model.feature_flag_approval_required import FeatureFlagApprovalRequired
from datadog_api_client_feature_flags.v2.model.feature_flag_approval_required_attributes import (
    FeatureFlagApprovalRequiredAttributes,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_approval_required_data_type import (
    FeatureFlagApprovalRequiredDataType,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_approval_required_response import (
    FeatureFlagApprovalRequiredResponse,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_approvals_data_type import FeatureFlagApprovalsDataType
from datadog_api_client_feature_flags.v2.model.feature_flag_attributes import FeatureFlagAttributes
from datadog_api_client_feature_flags.v2.model.feature_flag_bucketing_mode import FeatureFlagBucketingMode
from datadog_api_client_feature_flags.v2.model.feature_flag_change_event import FeatureFlagChangeEvent
from datadog_api_client_feature_flags.v2.model.feature_flag_change_event_action import FeatureFlagChangeEventAction
from datadog_api_client_feature_flags.v2.model.feature_flag_change_event_attributes import (
    FeatureFlagChangeEventAttributes,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_change_event_creation_source import (
    FeatureFlagChangeEventCreationSource,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_change_event_environment import (
    FeatureFlagChangeEventEnvironment,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_change_event_flag import FeatureFlagChangeEventFlag
from datadog_api_client_feature_flags.v2.model.feature_flag_change_event_property import FeatureFlagChangeEventProperty
from datadog_api_client_feature_flags.v2.model.feature_flag_change_event_suggestion_lifecycle_status import (
    FeatureFlagChangeEventSuggestionLifecycleStatus,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_change_event_suggestion_review import (
    FeatureFlagChangeEventSuggestionReview,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_change_event_suggestion_status import (
    FeatureFlagChangeEventSuggestionStatus,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_change_event_type import FeatureFlagChangeEventType
from datadog_api_client_feature_flags.v2.model.feature_flag_creation_source import FeatureFlagCreationSource
from datadog_api_client_feature_flags.v2.model.feature_flag_distribution_channel import FeatureFlagDistributionChannel
from datadog_api_client_feature_flags.v2.model.feature_flag_environment import FeatureFlagEnvironment
from datadog_api_client_feature_flags.v2.model.feature_flag_environment_list_item import FeatureFlagEnvironmentListItem
from datadog_api_client_feature_flags.v2.model.feature_flag_forbidden_response import FeatureFlagForbiddenResponse
from datadog_api_client_feature_flags.v2.model.feature_flag_history_pagination_meta import (
    FeatureFlagHistoryPaginationMeta,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_history_pagination_meta_page import (
    FeatureFlagHistoryPaginationMetaPage,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_jsonapi_error_response import (
    FeatureFlagJSONAPIErrorResponse,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_list_item import FeatureFlagListItem
from datadog_api_client_feature_flags.v2.model.feature_flag_list_item_attributes import FeatureFlagListItemAttributes
from datadog_api_client_feature_flags.v2.model.feature_flag_production_status import FeatureFlagProductionStatus
from datadog_api_client_feature_flags.v2.model.feature_flag_response import FeatureFlagResponse
from datadog_api_client_feature_flags.v2.model.feature_flag_staleness_code_reference import (
    FeatureFlagStalenessCodeReference,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_staleness_details import FeatureFlagStalenessDetails
from datadog_api_client_feature_flags.v2.model.feature_flag_staleness_recommended_action import (
    FeatureFlagStalenessRecommendedAction,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_staleness_status import FeatureFlagStalenessStatus
from datadog_api_client_feature_flags.v2.model.feature_flag_staleness_status_override import (
    FeatureFlagStalenessStatusOverride,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_status import FeatureFlagStatus
from datadog_api_client_feature_flags.v2.model.feature_flag_suggestion import FeatureFlagSuggestion
from datadog_api_client_feature_flags.v2.model.feature_flag_suggestion_attributes import FeatureFlagSuggestionAttributes
from datadog_api_client_feature_flags.v2.model.feature_flag_suggestion_attributes_current_status import (
    FeatureFlagSuggestionAttributesCurrentStatus,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_suggestion_attributes_lifecycle_status import (
    FeatureFlagSuggestionAttributesLifecycleStatus,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_suggestion_data_type import FeatureFlagSuggestionDataType
from datadog_api_client_feature_flags.v2.model.feature_flag_suggestion_experiment_action import (
    FeatureFlagSuggestionExperimentAction,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_suggestion_metadata import FeatureFlagSuggestionMetadata
from datadog_api_client_feature_flags.v2.model.feature_flag_suggestion_metadata_request import (
    FeatureFlagSuggestionMetadataRequest,
)
from datadog_api_client_feature_flags.v2.model.feature_flag_suggestion_response import FeatureFlagSuggestionResponse
from datadog_api_client_feature_flags.v2.model.feature_flags_pagination_links import FeatureFlagsPaginationLinks
from datadog_api_client_feature_flags.v2.model.feature_flags_pagination_meta import FeatureFlagsPaginationMeta
from datadog_api_client_feature_flags.v2.model.feature_flags_pagination_meta_page import FeatureFlagsPaginationMetaPage
from datadog_api_client_feature_flags.v2.model.guardrail_metric import GuardrailMetric
from datadog_api_client_feature_flags.v2.model.guardrail_metric_request import GuardrailMetricRequest
from datadog_api_client_feature_flags.v2.model.guardrail_trigger_action import GuardrailTriggerAction
from datadog_api_client_feature_flags.v2.model.jsonapi_error_item import JSONAPIErrorItem
from datadog_api_client_feature_flags.v2.model.jsonapi_error_item_source import JSONAPIErrorItemSource
from datadog_api_client_feature_flags.v2.model.jsonapi_error_response import JSONAPIErrorResponse
from datadog_api_client_feature_flags.v2.model.list_allocations_response import ListAllocationsResponse
from datadog_api_client_feature_flags.v2.model.list_environments_response import ListEnvironmentsResponse
from datadog_api_client_feature_flags.v2.model.list_feature_flag_history_response import ListFeatureFlagHistoryResponse
from datadog_api_client_feature_flags.v2.model.list_feature_flags_response import ListFeatureFlagsResponse
from datadog_api_client_feature_flags.v2.model.overwrite_allocations_request import OverwriteAllocationsRequest
from datadog_api_client_feature_flags.v2.model.patch_saved_filter_attributes import PatchSavedFilterAttributes
from datadog_api_client_feature_flags.v2.model.patch_saved_filter_conflict_response import (
    PatchSavedFilterConflictResponse,
)
from datadog_api_client_feature_flags.v2.model.patch_saved_filter_data import PatchSavedFilterData
from datadog_api_client_feature_flags.v2.model.patch_saved_filter_forbidden_response import (
    PatchSavedFilterForbiddenResponse,
)
from datadog_api_client_feature_flags.v2.model.patch_saved_filter_request import PatchSavedFilterRequest
from datadog_api_client_feature_flags.v2.model.reject_flag_suggestion_attributes import RejectFlagSuggestionAttributes
from datadog_api_client_feature_flags.v2.model.reject_flag_suggestion_data import RejectFlagSuggestionData
from datadog_api_client_feature_flags.v2.model.reject_flag_suggestion_request import RejectFlagSuggestionRequest
from datadog_api_client_feature_flags.v2.model.review_flag_suggestion_data_type import ReviewFlagSuggestionDataType
from datadog_api_client_feature_flags.v2.model.rollout_options import RolloutOptions
from datadog_api_client_feature_flags.v2.model.rollout_options_request import RolloutOptionsRequest
from datadog_api_client_feature_flags.v2.model.rollout_strategy import RolloutStrategy
from datadog_api_client_feature_flags.v2.model.saved_filter_api_error_response import SavedFilterAPIErrorResponse
from datadog_api_client_feature_flags.v2.model.saved_filter_approval_conflict_attributes import (
    SavedFilterApprovalConflictAttributes,
)
from datadog_api_client_feature_flags.v2.model.saved_filter_approval_conflict_data import (
    SavedFilterApprovalConflictData,
)
from datadog_api_client_feature_flags.v2.model.saved_filter_approval_conflict_response import (
    SavedFilterApprovalConflictResponse,
)
from datadog_api_client_feature_flags.v2.model.saved_filter_approval_conflict_type import (
    SavedFilterApprovalConflictType,
)
from datadog_api_client_feature_flags.v2.model.saved_filter_attributes import SavedFilterAttributes
from datadog_api_client_feature_flags.v2.model.saved_filter_condition import SavedFilterCondition
from datadog_api_client_feature_flags.v2.model.saved_filter_condition_operator import SavedFilterConditionOperator
from datadog_api_client_feature_flags.v2.model.saved_filter_condition_request import SavedFilterConditionRequest
from datadog_api_client_feature_flags.v2.model.saved_filter_creation_type import SavedFilterCreationType
from datadog_api_client_feature_flags.v2.model.saved_filter_data import SavedFilterData
from datadog_api_client_feature_flags.v2.model.saved_filter_data_type import SavedFilterDataType
from datadog_api_client_feature_flags.v2.model.saved_filter_environment_reference import SavedFilterEnvironmentReference
from datadog_api_client_feature_flags.v2.model.saved_filter_flag_reference import SavedFilterFlagReference
from datadog_api_client_feature_flags.v2.model.saved_filter_jsonapi_error_response import (
    SavedFilterJSONAPIErrorResponse,
)
from datadog_api_client_feature_flags.v2.model.saved_filter_permission_denied_attributes import (
    SavedFilterPermissionDeniedAttributes,
)
from datadog_api_client_feature_flags.v2.model.saved_filter_permission_denied_data import (
    SavedFilterPermissionDeniedData,
)
from datadog_api_client_feature_flags.v2.model.saved_filter_permission_denied_response import (
    SavedFilterPermissionDeniedResponse,
)
from datadog_api_client_feature_flags.v2.model.saved_filter_permission_denied_type import (
    SavedFilterPermissionDeniedType,
)
from datadog_api_client_feature_flags.v2.model.saved_filter_response import SavedFilterResponse
from datadog_api_client_feature_flags.v2.model.saved_filter_summary_attributes import SavedFilterSummaryAttributes
from datadog_api_client_feature_flags.v2.model.saved_filter_summary_data import SavedFilterSummaryData
from datadog_api_client_feature_flags.v2.model.saved_filter_targeting_rule import SavedFilterTargetingRule
from datadog_api_client_feature_flags.v2.model.saved_filter_targeting_rule_request import (
    SavedFilterTargetingRuleRequest,
)
from datadog_api_client_feature_flags.v2.model.saved_filters_list_meta import SavedFiltersListMeta
from datadog_api_client_feature_flags.v2.model.saved_filters_list_response import SavedFiltersListResponse
from datadog_api_client_feature_flags.v2.model.targeting_rule import TargetingRule
from datadog_api_client_feature_flags.v2.model.targeting_rule_request import TargetingRuleRequest
from datadog_api_client_feature_flags.v2.model.update_environment_attributes import UpdateEnvironmentAttributes
from datadog_api_client_feature_flags.v2.model.update_environment_data import UpdateEnvironmentData
from datadog_api_client_feature_flags.v2.model.update_environment_data_type import UpdateEnvironmentDataType
from datadog_api_client_feature_flags.v2.model.update_environment_request import UpdateEnvironmentRequest
from datadog_api_client_feature_flags.v2.model.update_feature_flag_approvals_attributes import (
    UpdateFeatureFlagApprovalsAttributes,
)
from datadog_api_client_feature_flags.v2.model.update_feature_flag_approvals_data import UpdateFeatureFlagApprovalsData
from datadog_api_client_feature_flags.v2.model.update_feature_flag_approvals_request import (
    UpdateFeatureFlagApprovalsRequest,
)
from datadog_api_client_feature_flags.v2.model.update_feature_flag_attributes import UpdateFeatureFlagAttributes
from datadog_api_client_feature_flags.v2.model.update_feature_flag_data import UpdateFeatureFlagData
from datadog_api_client_feature_flags.v2.model.update_feature_flag_data_type import UpdateFeatureFlagDataType
from datadog_api_client_feature_flags.v2.model.update_feature_flag_request import UpdateFeatureFlagRequest
from datadog_api_client_feature_flags.v2.model.update_feature_flag_staleness_status import (
    UpdateFeatureFlagStalenessStatus,
)
from datadog_api_client_feature_flags.v2.model.update_variant_attributes import UpdateVariantAttributes
from datadog_api_client_feature_flags.v2.model.update_variant_data import UpdateVariantData
from datadog_api_client_feature_flags.v2.model.update_variant_request import UpdateVariantRequest
from datadog_api_client_feature_flags.v2.model.upsert_allocation_request import UpsertAllocationRequest
from datadog_api_client_feature_flags.v2.model.value_type import ValueType
from datadog_api_client_feature_flags.v2.model.variant import Variant
from datadog_api_client_feature_flags.v2.model.variant_data_type import VariantDataType
from datadog_api_client_feature_flags.v2.model.variant_response import VariantResponse
from datadog_api_client_feature_flags.v2.model.variant_response_attributes import VariantResponseAttributes
from datadog_api_client_feature_flags.v2.model.variant_response_data import VariantResponseData
from datadog_api_client_feature_flags.v2.model.variant_weight import VariantWeight
from datadog_api_client_feature_flags.v2.model.variant_weight_request import VariantWeightRequest

__all__ = [
    "APIErrorResponse",
    "Allocation",
    "AllocationDataRequest",
    "AllocationDataResponse",
    "AllocationDataType",
    "AllocationExposureGuardrailTrigger",
    "AllocationExposureRolloutStep",
    "AllocationExposureSchedule",
    "AllocationExposureScheduleData",
    "AllocationExposureScheduleDataType",
    "AllocationExposureScheduleResponse",
    "AllocationResponse",
    "AllocationType",
    "ApproveFlagSuggestionAttributes",
    "ApproveFlagSuggestionData",
    "ApproveFlagSuggestionRequest",
    "Condition",
    "ConditionOperator",
    "ConditionRequest",
    "CreateAllocationsRequest",
    "CreateEnvironmentAttributes",
    "CreateEnvironmentData",
    "CreateEnvironmentDataType",
    "CreateEnvironmentRequest",
    "CreateFeatureFlagAttributes",
    "CreateFeatureFlagData",
    "CreateFeatureFlagDataType",
    "CreateFeatureFlagRequest",
    "CreateFeatureFlagStalenessStatus",
    "CreateFlagSuggestionAttributes",
    "CreateFlagSuggestionData",
    "CreateFlagSuggestionRequest",
    "CreateSavedFilterAttributes",
    "CreateSavedFilterData",
    "CreateSavedFilterRequest",
    "CreateVariant",
    "CreateVariantData",
    "CreateVariantRequest",
    "Environment",
    "EnvironmentAttributes",
    "EnvironmentResponse",
    "EnvironmentSubjectAuthorizationState",
    "EnvironmentsPaginationMeta",
    "EnvironmentsPaginationMetaPage",
    "ExposureRolloutStepRequest",
    "ExposureScheduleRequest",
    "FeatureFlag",
    "FeatureFlagAPIErrorResponse",
    "FeatureFlagApprovalRequired",
    "FeatureFlagApprovalRequiredAttributes",
    "FeatureFlagApprovalRequiredDataType",
    "FeatureFlagApprovalRequiredResponse",
    "FeatureFlagApprovalsDataType",
    "FeatureFlagAttributes",
    "FeatureFlagBucketingMode",
    "FeatureFlagChangeEvent",
    "FeatureFlagChangeEventAction",
    "FeatureFlagChangeEventAttributes",
    "FeatureFlagChangeEventCreationSource",
    "FeatureFlagChangeEventEnvironment",
    "FeatureFlagChangeEventFlag",
    "FeatureFlagChangeEventProperty",
    "FeatureFlagChangeEventSuggestionLifecycleStatus",
    "FeatureFlagChangeEventSuggestionReview",
    "FeatureFlagChangeEventSuggestionStatus",
    "FeatureFlagChangeEventType",
    "FeatureFlagCreationSource",
    "FeatureFlagDistributionChannel",
    "FeatureFlagEnvironment",
    "FeatureFlagEnvironmentListItem",
    "FeatureFlagForbiddenResponse",
    "FeatureFlagHistoryPaginationMeta",
    "FeatureFlagHistoryPaginationMetaPage",
    "FeatureFlagJSONAPIErrorResponse",
    "FeatureFlagListItem",
    "FeatureFlagListItemAttributes",
    "FeatureFlagProductionStatus",
    "FeatureFlagResponse",
    "FeatureFlagStalenessCodeReference",
    "FeatureFlagStalenessDetails",
    "FeatureFlagStalenessRecommendedAction",
    "FeatureFlagStalenessStatus",
    "FeatureFlagStalenessStatusOverride",
    "FeatureFlagStatus",
    "FeatureFlagSuggestion",
    "FeatureFlagSuggestionAttributes",
    "FeatureFlagSuggestionAttributesCurrentStatus",
    "FeatureFlagSuggestionAttributesLifecycleStatus",
    "FeatureFlagSuggestionDataType",
    "FeatureFlagSuggestionExperimentAction",
    "FeatureFlagSuggestionMetadata",
    "FeatureFlagSuggestionMetadataRequest",
    "FeatureFlagSuggestionResponse",
    "FeatureFlagsPaginationLinks",
    "FeatureFlagsPaginationMeta",
    "FeatureFlagsPaginationMetaPage",
    "GuardrailMetric",
    "GuardrailMetricRequest",
    "GuardrailTriggerAction",
    "JSONAPIErrorItem",
    "JSONAPIErrorItemSource",
    "JSONAPIErrorResponse",
    "ListAllocationsResponse",
    "ListEnvironmentsResponse",
    "ListFeatureFlagHistoryResponse",
    "ListFeatureFlagsResponse",
    "OverwriteAllocationsRequest",
    "PatchSavedFilterAttributes",
    "PatchSavedFilterConflictResponse",
    "PatchSavedFilterData",
    "PatchSavedFilterForbiddenResponse",
    "PatchSavedFilterRequest",
    "RejectFlagSuggestionAttributes",
    "RejectFlagSuggestionData",
    "RejectFlagSuggestionRequest",
    "ReviewFlagSuggestionDataType",
    "RolloutOptions",
    "RolloutOptionsRequest",
    "RolloutStrategy",
    "SavedFilterAPIErrorResponse",
    "SavedFilterApprovalConflictAttributes",
    "SavedFilterApprovalConflictData",
    "SavedFilterApprovalConflictResponse",
    "SavedFilterApprovalConflictType",
    "SavedFilterAttributes",
    "SavedFilterCondition",
    "SavedFilterConditionOperator",
    "SavedFilterConditionRequest",
    "SavedFilterCreationType",
    "SavedFilterData",
    "SavedFilterDataType",
    "SavedFilterEnvironmentReference",
    "SavedFilterFlagReference",
    "SavedFilterJSONAPIErrorResponse",
    "SavedFilterPermissionDeniedAttributes",
    "SavedFilterPermissionDeniedData",
    "SavedFilterPermissionDeniedResponse",
    "SavedFilterPermissionDeniedType",
    "SavedFilterResponse",
    "SavedFilterSummaryAttributes",
    "SavedFilterSummaryData",
    "SavedFilterTargetingRule",
    "SavedFilterTargetingRuleRequest",
    "SavedFiltersListMeta",
    "SavedFiltersListResponse",
    "TargetingRule",
    "TargetingRuleRequest",
    "UpdateEnvironmentAttributes",
    "UpdateEnvironmentData",
    "UpdateEnvironmentDataType",
    "UpdateEnvironmentRequest",
    "UpdateFeatureFlagApprovalsAttributes",
    "UpdateFeatureFlagApprovalsData",
    "UpdateFeatureFlagApprovalsRequest",
    "UpdateFeatureFlagAttributes",
    "UpdateFeatureFlagData",
    "UpdateFeatureFlagDataType",
    "UpdateFeatureFlagRequest",
    "UpdateFeatureFlagStalenessStatus",
    "UpdateVariantAttributes",
    "UpdateVariantData",
    "UpdateVariantRequest",
    "UpsertAllocationRequest",
    "ValueType",
    "Variant",
    "VariantDataType",
    "VariantResponse",
    "VariantResponseAttributes",
    "VariantResponseData",
    "VariantWeight",
    "VariantWeightRequest",
]
