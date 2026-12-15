from datadog_api_client_dashboards.v2.model.api_error_response import APIErrorResponse
from datadog_api_client_dashboards.v2.model.annotation_attributes import AnnotationAttributes
from datadog_api_client_dashboards.v2.model.annotation_color import AnnotationColor
from datadog_api_client_dashboards.v2.model.annotation_create_attributes import AnnotationCreateAttributes
from datadog_api_client_dashboards.v2.model.annotation_create_request import AnnotationCreateRequest
from datadog_api_client_dashboards.v2.model.annotation_data import AnnotationData
from datadog_api_client_dashboards.v2.model.annotation_in_page import AnnotationInPage
from datadog_api_client_dashboards.v2.model.annotation_kind import AnnotationKind
from datadog_api_client_dashboards.v2.model.annotation_request_data import AnnotationRequestData
from datadog_api_client_dashboards.v2.model.annotation_response import AnnotationResponse
from datadog_api_client_dashboards.v2.model.annotation_type import AnnotationType
from datadog_api_client_dashboards.v2.model.annotation_update_request import AnnotationUpdateRequest
from datadog_api_client_dashboards.v2.model.annotations_in_page_map import AnnotationsInPageMap
from datadog_api_client_dashboards.v2.model.annotations_response import AnnotationsResponse
from datadog_api_client_dashboards.v2.model.create_snapshot_additional_config import CreateSnapshotAdditionalConfig
from datadog_api_client_dashboards.v2.model.create_snapshot_data_attributes_request import (
    CreateSnapshotDataAttributesRequest,
)
from datadog_api_client_dashboards.v2.model.create_snapshot_data_attributes_response import (
    CreateSnapshotDataAttributesResponse,
)
from datadog_api_client_dashboards.v2.model.create_snapshot_data_request import CreateSnapshotDataRequest
from datadog_api_client_dashboards.v2.model.create_snapshot_data_response import CreateSnapshotDataResponse
from datadog_api_client_dashboards.v2.model.create_snapshot_request import CreateSnapshotRequest
from datadog_api_client_dashboards.v2.model.create_snapshot_response import CreateSnapshotResponse
from datadog_api_client_dashboards.v2.model.create_snapshot_ttl import CreateSnapshotTTL
from datadog_api_client_dashboards.v2.model.create_snapshot_template_variable import CreateSnapshotTemplateVariable
from datadog_api_client_dashboards.v2.model.create_snapshot_timeseries_legend_type import (
    CreateSnapshotTimeseriesLegendType,
)
from datadog_api_client_dashboards.v2.model.create_snapshot_type import CreateSnapshotType
from datadog_api_client_dashboards.v2.model.creator import Creator
from datadog_api_client_dashboards.v2.model.dashboard_list_add_items_request import DashboardListAddItemsRequest
from datadog_api_client_dashboards.v2.model.dashboard_list_add_items_response import DashboardListAddItemsResponse
from datadog_api_client_dashboards.v2.model.dashboard_list_delete_items_request import DashboardListDeleteItemsRequest
from datadog_api_client_dashboards.v2.model.dashboard_list_delete_items_response import DashboardListDeleteItemsResponse
from datadog_api_client_dashboards.v2.model.dashboard_list_item import DashboardListItem
from datadog_api_client_dashboards.v2.model.dashboard_list_item_request import DashboardListItemRequest
from datadog_api_client_dashboards.v2.model.dashboard_list_item_response import DashboardListItemResponse
from datadog_api_client_dashboards.v2.model.dashboard_list_items import DashboardListItems
from datadog_api_client_dashboards.v2.model.dashboard_list_update_items_request import DashboardListUpdateItemsRequest
from datadog_api_client_dashboards.v2.model.dashboard_list_update_items_response import DashboardListUpdateItemsResponse
from datadog_api_client_dashboards.v2.model.dashboard_type import DashboardType
from datadog_api_client_dashboards.v2.model.dashboard_usage import DashboardUsage
from datadog_api_client_dashboards.v2.model.dashboard_usage_attributes import DashboardUsageAttributes
from datadog_api_client_dashboards.v2.model.dashboard_usage_response import DashboardUsageResponse
from datadog_api_client_dashboards.v2.model.dashboard_usage_type import DashboardUsageType
from datadog_api_client_dashboards.v2.model.dashboard_usage_user import DashboardUsageUser
from datadog_api_client_dashboards.v2.model.dataset_report_schedule_list_response import (
    DatasetReportScheduleListResponse,
)
from datadog_api_client_dashboards.v2.model.dataset_report_schedule_resource_type import (
    DatasetReportScheduleResourceType,
)
from datadog_api_client_dashboards.v2.model.dataset_report_schedule_response_attributes import (
    DatasetReportScheduleResponseAttributes,
)
from datadog_api_client_dashboards.v2.model.dataset_report_schedule_response_data import (
    DatasetReportScheduleResponseData,
)
from datadog_api_client_dashboards.v2.model.jsonapi_error_item import JSONAPIErrorItem
from datadog_api_client_dashboards.v2.model.jsonapi_error_item_source import JSONAPIErrorItemSource
from datadog_api_client_dashboards.v2.model.jsonapi_error_response import JSONAPIErrorResponse
from datadog_api_client_dashboards.v2.model.list_dashboards_usage_response import ListDashboardsUsageResponse
from datadog_api_client_dashboards.v2.model.list_dashboards_usage_response_links import ListDashboardsUsageResponseLinks
from datadog_api_client_dashboards.v2.model.list_dashboards_usage_response_meta import ListDashboardsUsageResponseMeta
from datadog_api_client_dashboards.v2.model.list_powerpacks_response import ListPowerpacksResponse
from datadog_api_client_dashboards.v2.model.list_shared_dashboards_response import ListSharedDashboardsResponse
from datadog_api_client_dashboards.v2.model.organizations_type import OrganizationsType
from datadog_api_client_dashboards.v2.model.page_annotations_attributes import PageAnnotationsAttributes
from datadog_api_client_dashboards.v2.model.page_annotations_data import PageAnnotationsData
from datadog_api_client_dashboards.v2.model.page_annotations_response import PageAnnotationsResponse
from datadog_api_client_dashboards.v2.model.page_annotations_type import PageAnnotationsType
from datadog_api_client_dashboards.v2.model.pagination_meta_page import PaginationMetaPage
from datadog_api_client_dashboards.v2.model.pagination_meta_page_type import PaginationMetaPageType
from datadog_api_client_dashboards.v2.model.powerpack import Powerpack
from datadog_api_client_dashboards.v2.model.powerpack_attributes import PowerpackAttributes
from datadog_api_client_dashboards.v2.model.powerpack_data import PowerpackData
from datadog_api_client_dashboards.v2.model.powerpack_group_widget import PowerpackGroupWidget
from datadog_api_client_dashboards.v2.model.powerpack_group_widget_definition import PowerpackGroupWidgetDefinition
from datadog_api_client_dashboards.v2.model.powerpack_group_widget_layout import PowerpackGroupWidgetLayout
from datadog_api_client_dashboards.v2.model.powerpack_inner_widget_layout import PowerpackInnerWidgetLayout
from datadog_api_client_dashboards.v2.model.powerpack_inner_widgets import PowerpackInnerWidgets
from datadog_api_client_dashboards.v2.model.powerpack_relationships import PowerpackRelationships
from datadog_api_client_dashboards.v2.model.powerpack_response import PowerpackResponse
from datadog_api_client_dashboards.v2.model.powerpack_response_links import PowerpackResponseLinks
from datadog_api_client_dashboards.v2.model.powerpack_template_variable import PowerpackTemplateVariable
from datadog_api_client_dashboards.v2.model.powerpacks_response_meta import PowerpacksResponseMeta
from datadog_api_client_dashboards.v2.model.powerpacks_response_meta_pagination import PowerpacksResponseMetaPagination
from datadog_api_client_dashboards.v2.model.print_report_request import PrintReportRequest
from datadog_api_client_dashboards.v2.model.print_report_request_attributes import PrintReportRequestAttributes
from datadog_api_client_dashboards.v2.model.print_report_request_data import PrintReportRequestData
from datadog_api_client_dashboards.v2.model.print_report_response import PrintReportResponse
from datadog_api_client_dashboards.v2.model.print_report_response_attributes import PrintReportResponseAttributes
from datadog_api_client_dashboards.v2.model.print_report_response_data import PrintReportResponseData
from datadog_api_client_dashboards.v2.model.print_report_type import PrintReportType
from datadog_api_client_dashboards.v2.model.relationship_to_organization import RelationshipToOrganization
from datadog_api_client_dashboards.v2.model.relationship_to_organization_data import RelationshipToOrganizationData
from datadog_api_client_dashboards.v2.model.relationship_to_organizations import RelationshipToOrganizations
from datadog_api_client_dashboards.v2.model.relationship_to_role_data import RelationshipToRoleData
from datadog_api_client_dashboards.v2.model.relationship_to_roles import RelationshipToRoles
from datadog_api_client_dashboards.v2.model.relationship_to_user import RelationshipToUser
from datadog_api_client_dashboards.v2.model.relationship_to_user_data import RelationshipToUserData
from datadog_api_client_dashboards.v2.model.relationship_to_users import RelationshipToUsers
from datadog_api_client_dashboards.v2.model.report_schedule_author import ReportScheduleAuthor
from datadog_api_client_dashboards.v2.model.report_schedule_author_attributes import ReportScheduleAuthorAttributes
from datadog_api_client_dashboards.v2.model.report_schedule_author_relationship import ReportScheduleAuthorRelationship
from datadog_api_client_dashboards.v2.model.report_schedule_author_relationship_data import (
    ReportScheduleAuthorRelationshipData,
)
from datadog_api_client_dashboards.v2.model.report_schedule_author_type import ReportScheduleAuthorType
from datadog_api_client_dashboards.v2.model.report_schedule_create_request import ReportScheduleCreateRequest
from datadog_api_client_dashboards.v2.model.report_schedule_create_request_attributes import (
    ReportScheduleCreateRequestAttributes,
)
from datadog_api_client_dashboards.v2.model.report_schedule_create_request_data import ReportScheduleCreateRequestData
from datadog_api_client_dashboards.v2.model.report_schedule_delivery_format import ReportScheduleDeliveryFormat
from datadog_api_client_dashboards.v2.model.report_schedule_included_resource import ReportScheduleIncludedResource
from datadog_api_client_dashboards.v2.model.report_schedule_included_resource_type import (
    ReportScheduleIncludedResourceType,
)
from datadog_api_client_dashboards.v2.model.report_schedule_index_template_variable import (
    ReportScheduleIndexTemplateVariable,
)
from datadog_api_client_dashboards.v2.model.report_schedule_list_resource_relationship import (
    ReportScheduleListResourceRelationship,
)
from datadog_api_client_dashboards.v2.model.report_schedule_list_resource_relationship_data import (
    ReportScheduleListResourceRelationshipData,
)
from datadog_api_client_dashboards.v2.model.report_schedule_list_response import ReportScheduleListResponse
from datadog_api_client_dashboards.v2.model.report_schedule_list_response_attributes import (
    ReportScheduleListResponseAttributes,
)
from datadog_api_client_dashboards.v2.model.report_schedule_list_response_data import ReportScheduleListResponseData
from datadog_api_client_dashboards.v2.model.report_schedule_list_response_links import ReportScheduleListResponseLinks
from datadog_api_client_dashboards.v2.model.report_schedule_list_response_meta import ReportScheduleListResponseMeta
from datadog_api_client_dashboards.v2.model.report_schedule_list_response_pagination import (
    ReportScheduleListResponsePagination,
)
from datadog_api_client_dashboards.v2.model.report_schedule_list_response_pagination_type import (
    ReportScheduleListResponsePaginationType,
)
from datadog_api_client_dashboards.v2.model.report_schedule_list_response_relationships import (
    ReportScheduleListResponseRelationships,
)
from datadog_api_client_dashboards.v2.model.report_schedule_patch_request import ReportSchedulePatchRequest
from datadog_api_client_dashboards.v2.model.report_schedule_patch_request_attributes import (
    ReportSchedulePatchRequestAttributes,
)
from datadog_api_client_dashboards.v2.model.report_schedule_patch_request_data import ReportSchedulePatchRequestData
from datadog_api_client_dashboards.v2.model.report_schedule_resource import ReportScheduleResource
from datadog_api_client_dashboards.v2.model.report_schedule_resource_attributes import ReportScheduleResourceAttributes
from datadog_api_client_dashboards.v2.model.report_schedule_resource_type import ReportScheduleResourceType
from datadog_api_client_dashboards.v2.model.report_schedule_response import ReportScheduleResponse
from datadog_api_client_dashboards.v2.model.report_schedule_response_attributes import ReportScheduleResponseAttributes
from datadog_api_client_dashboards.v2.model.report_schedule_response_attributes_delivery_format import (
    ReportScheduleResponseAttributesDeliveryFormat,
)
from datadog_api_client_dashboards.v2.model.report_schedule_response_data import ReportScheduleResponseData
from datadog_api_client_dashboards.v2.model.report_schedule_response_relationships import (
    ReportScheduleResponseRelationships,
)
from datadog_api_client_dashboards.v2.model.report_schedule_status import ReportScheduleStatus
from datadog_api_client_dashboards.v2.model.report_schedule_template_variable import ReportScheduleTemplateVariable
from datadog_api_client_dashboards.v2.model.report_schedule_toggle_request import ReportScheduleToggleRequest
from datadog_api_client_dashboards.v2.model.report_schedule_toggle_request_attributes import (
    ReportScheduleToggleRequestAttributes,
)
from datadog_api_client_dashboards.v2.model.report_schedule_toggle_request_data import ReportScheduleToggleRequestData
from datadog_api_client_dashboards.v2.model.report_schedule_type import ReportScheduleType
from datadog_api_client_dashboards.v2.model.roles_type import RolesType
from datadog_api_client_dashboards.v2.model.secure_embed_create_request import SecureEmbedCreateRequest
from datadog_api_client_dashboards.v2.model.secure_embed_create_request_attributes import (
    SecureEmbedCreateRequestAttributes,
)
from datadog_api_client_dashboards.v2.model.secure_embed_create_request_data import SecureEmbedCreateRequestData
from datadog_api_client_dashboards.v2.model.secure_embed_create_response import SecureEmbedCreateResponse
from datadog_api_client_dashboards.v2.model.secure_embed_create_response_attributes import (
    SecureEmbedCreateResponseAttributes,
)
from datadog_api_client_dashboards.v2.model.secure_embed_create_response_data import SecureEmbedCreateResponseData
from datadog_api_client_dashboards.v2.model.secure_embed_create_response_type import SecureEmbedCreateResponseType
from datadog_api_client_dashboards.v2.model.secure_embed_get_response import SecureEmbedGetResponse
from datadog_api_client_dashboards.v2.model.secure_embed_get_response_attributes import SecureEmbedGetResponseAttributes
from datadog_api_client_dashboards.v2.model.secure_embed_get_response_data import SecureEmbedGetResponseData
from datadog_api_client_dashboards.v2.model.secure_embed_get_response_type import SecureEmbedGetResponseType
from datadog_api_client_dashboards.v2.model.secure_embed_global_time import SecureEmbedGlobalTime
from datadog_api_client_dashboards.v2.model.secure_embed_global_time_live_span import SecureEmbedGlobalTimeLiveSpan
from datadog_api_client_dashboards.v2.model.secure_embed_request_type import SecureEmbedRequestType
from datadog_api_client_dashboards.v2.model.secure_embed_selectable_template_variable import (
    SecureEmbedSelectableTemplateVariable,
)
from datadog_api_client_dashboards.v2.model.secure_embed_share_type import SecureEmbedShareType
from datadog_api_client_dashboards.v2.model.secure_embed_status import SecureEmbedStatus
from datadog_api_client_dashboards.v2.model.secure_embed_update_request import SecureEmbedUpdateRequest
from datadog_api_client_dashboards.v2.model.secure_embed_update_request_attributes import (
    SecureEmbedUpdateRequestAttributes,
)
from datadog_api_client_dashboards.v2.model.secure_embed_update_request_data import SecureEmbedUpdateRequestData
from datadog_api_client_dashboards.v2.model.secure_embed_update_request_type import SecureEmbedUpdateRequestType
from datadog_api_client_dashboards.v2.model.secure_embed_update_response import SecureEmbedUpdateResponse
from datadog_api_client_dashboards.v2.model.secure_embed_update_response_attributes import (
    SecureEmbedUpdateResponseAttributes,
)
from datadog_api_client_dashboards.v2.model.secure_embed_update_response_data import SecureEmbedUpdateResponseData
from datadog_api_client_dashboards.v2.model.secure_embed_update_response_type import SecureEmbedUpdateResponseType
from datadog_api_client_dashboards.v2.model.secure_embed_viewing_preferences import SecureEmbedViewingPreferences
from datadog_api_client_dashboards.v2.model.secure_embed_viewing_preferences_theme import (
    SecureEmbedViewingPreferencesTheme,
)
from datadog_api_client_dashboards.v2.model.shared_dashboard_global_time import SharedDashboardGlobalTime
from datadog_api_client_dashboards.v2.model.shared_dashboard_included import SharedDashboardIncluded
from datadog_api_client_dashboards.v2.model.shared_dashboard_included_dashboard import SharedDashboardIncludedDashboard
from datadog_api_client_dashboards.v2.model.shared_dashboard_included_dashboard_attributes import (
    SharedDashboardIncludedDashboardAttributes,
)
from datadog_api_client_dashboards.v2.model.shared_dashboard_included_dashboard_type import (
    SharedDashboardIncludedDashboardType,
)
from datadog_api_client_dashboards.v2.model.shared_dashboard_included_user import SharedDashboardIncludedUser
from datadog_api_client_dashboards.v2.model.shared_dashboard_included_user_attributes import (
    SharedDashboardIncludedUserAttributes,
)
from datadog_api_client_dashboards.v2.model.shared_dashboard_invitee import SharedDashboardInvitee
from datadog_api_client_dashboards.v2.model.shared_dashboard_relationship_dashboard import (
    SharedDashboardRelationshipDashboard,
)
from datadog_api_client_dashboards.v2.model.shared_dashboard_relationship_dashboard_data import (
    SharedDashboardRelationshipDashboardData,
)
from datadog_api_client_dashboards.v2.model.shared_dashboard_relationship_sharer import (
    SharedDashboardRelationshipSharer,
)
from datadog_api_client_dashboards.v2.model.shared_dashboard_relationships import SharedDashboardRelationships
from datadog_api_client_dashboards.v2.model.shared_dashboard_response import SharedDashboardResponse
from datadog_api_client_dashboards.v2.model.shared_dashboard_response_attributes import (
    SharedDashboardResponseAttributes,
)
from datadog_api_client_dashboards.v2.model.shared_dashboard_selectable_template_variable import (
    SharedDashboardSelectableTemplateVariable,
)
from datadog_api_client_dashboards.v2.model.shared_dashboard_share_type import SharedDashboardShareType
from datadog_api_client_dashboards.v2.model.shared_dashboard_status import SharedDashboardStatus
from datadog_api_client_dashboards.v2.model.shared_dashboard_type import SharedDashboardType
from datadog_api_client_dashboards.v2.model.shared_dashboard_viewing_preferences import (
    SharedDashboardViewingPreferences,
)
from datadog_api_client_dashboards.v2.model.shared_dashboard_viewing_preferences_theme import (
    SharedDashboardViewingPreferencesTheme,
)
from datadog_api_client_dashboards.v2.model.stegadography_get_widgets_request import StegadographyGetWidgetsRequest
from datadog_api_client_dashboards.v2.model.stegadography_get_widgets_response import StegadographyGetWidgetsResponse
from datadog_api_client_dashboards.v2.model.stegadography_widget import StegadographyWidget
from datadog_api_client_dashboards.v2.model.stegadography_widget_attributes import StegadographyWidgetAttributes
from datadog_api_client_dashboards.v2.model.stegadography_widget_type import StegadographyWidgetType
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_anomaly import (
    TimeseriesAnomalyInvestigationAnomaly,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_anomaly_finding import (
    TimeseriesAnomalyInvestigationAnomalyFinding,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_anomaly_finding_type import (
    TimeseriesAnomalyInvestigationAnomalyFindingType,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_anomaly_type import (
    TimeseriesAnomalyInvestigationAnomalyType,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_complete_status import (
    TimeseriesAnomalyInvestigationCompleteStatus,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_configuration_source import (
    TimeseriesAnomalyInvestigationConfigurationSource,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_data_source import (
    TimeseriesAnomalyInvestigationDataSource,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_detection import (
    TimeseriesAnomalyInvestigationDetection,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_finding import (
    TimeseriesAnomalyInvestigationFinding,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_finding_synonym import (
    TimeseriesAnomalyInvestigationFindingSynonym,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_finding_tag import (
    TimeseriesAnomalyInvestigationFindingTag,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_formula import (
    TimeseriesAnomalyInvestigationFormula,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_formula_limit import (
    TimeseriesAnomalyInvestigationFormulaLimit,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_formula_limit_order import (
    TimeseriesAnomalyInvestigationFormulaLimitOrder,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_influence_type import (
    TimeseriesAnomalyInvestigationInfluenceType,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_influential_tag_finding import (
    TimeseriesAnomalyInvestigationInfluentialTagFinding,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_influential_tag_finding_type import (
    TimeseriesAnomalyInvestigationInfluentialTagFindingType,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_interval import (
    TimeseriesAnomalyInvestigationInterval,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_maximum_deviation import (
    TimeseriesAnomalyInvestigationMaximumDeviation,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_meta_type import (
    TimeseriesAnomalyInvestigationMetaType,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_metric_query import (
    TimeseriesAnomalyInvestigationMetricQuery,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_query_execution_status import (
    TimeseriesAnomalyInvestigationQueryExecutionStatus,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_query_status import (
    TimeseriesAnomalyInvestigationQueryStatus,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_request import (
    TimeseriesAnomalyInvestigationRequest,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_request_attributes import (
    TimeseriesAnomalyInvestigationRequestAttributes,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_request_data import (
    TimeseriesAnomalyInvestigationRequestData,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_response import (
    TimeseriesAnomalyInvestigationResponse,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_response_attributes import (
    TimeseriesAnomalyInvestigationResponseAttributes,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_response_data import (
    TimeseriesAnomalyInvestigationResponseData,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_response_id import (
    TimeseriesAnomalyInvestigationResponseID,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_response_meta import (
    TimeseriesAnomalyInvestigationResponseMeta,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_result import (
    TimeseriesAnomalyInvestigationResult,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_results_warning import (
    TimeseriesAnomalyInvestigationResultsWarning,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_series import (
    TimeseriesAnomalyInvestigationSeries,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_tag_analysis import (
    TimeseriesAnomalyInvestigationTagAnalysis,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_tag_analysis_status import (
    TimeseriesAnomalyInvestigationTagAnalysisStatus,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_timeseries_request import (
    TimeseriesAnomalyInvestigationTimeseriesRequest,
)
from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_type import (
    TimeseriesAnomalyInvestigationType,
)
from datadog_api_client_dashboards.v2.model.user import User
from datadog_api_client_dashboards.v2.model.user_attributes import UserAttributes
from datadog_api_client_dashboards.v2.model.user_relationship_data import UserRelationshipData
from datadog_api_client_dashboards.v2.model.user_resource_type import UserResourceType
from datadog_api_client_dashboards.v2.model.user_response_relationships import UserResponseRelationships
from datadog_api_client_dashboards.v2.model.users_type import UsersType
from datadog_api_client_dashboards.v2.model.widget_annotations_map import WidgetAnnotationsMap
from datadog_api_client_dashboards.v2.model.widget_live_span import WidgetLiveSpan

__all__ = [
    "APIErrorResponse",
    "AnnotationAttributes",
    "AnnotationColor",
    "AnnotationCreateAttributes",
    "AnnotationCreateRequest",
    "AnnotationData",
    "AnnotationInPage",
    "AnnotationKind",
    "AnnotationRequestData",
    "AnnotationResponse",
    "AnnotationType",
    "AnnotationUpdateRequest",
    "AnnotationsInPageMap",
    "AnnotationsResponse",
    "CreateSnapshotAdditionalConfig",
    "CreateSnapshotDataAttributesRequest",
    "CreateSnapshotDataAttributesResponse",
    "CreateSnapshotDataRequest",
    "CreateSnapshotDataResponse",
    "CreateSnapshotRequest",
    "CreateSnapshotResponse",
    "CreateSnapshotTTL",
    "CreateSnapshotTemplateVariable",
    "CreateSnapshotTimeseriesLegendType",
    "CreateSnapshotType",
    "Creator",
    "DashboardListAddItemsRequest",
    "DashboardListAddItemsResponse",
    "DashboardListDeleteItemsRequest",
    "DashboardListDeleteItemsResponse",
    "DashboardListItem",
    "DashboardListItemRequest",
    "DashboardListItemResponse",
    "DashboardListItems",
    "DashboardListUpdateItemsRequest",
    "DashboardListUpdateItemsResponse",
    "DashboardType",
    "DashboardUsage",
    "DashboardUsageAttributes",
    "DashboardUsageResponse",
    "DashboardUsageType",
    "DashboardUsageUser",
    "DatasetReportScheduleListResponse",
    "DatasetReportScheduleResourceType",
    "DatasetReportScheduleResponseAttributes",
    "DatasetReportScheduleResponseData",
    "JSONAPIErrorItem",
    "JSONAPIErrorItemSource",
    "JSONAPIErrorResponse",
    "ListDashboardsUsageResponse",
    "ListDashboardsUsageResponseLinks",
    "ListDashboardsUsageResponseMeta",
    "ListPowerpacksResponse",
    "ListSharedDashboardsResponse",
    "OrganizationsType",
    "PageAnnotationsAttributes",
    "PageAnnotationsData",
    "PageAnnotationsResponse",
    "PageAnnotationsType",
    "PaginationMetaPage",
    "PaginationMetaPageType",
    "Powerpack",
    "PowerpackAttributes",
    "PowerpackData",
    "PowerpackGroupWidget",
    "PowerpackGroupWidgetDefinition",
    "PowerpackGroupWidgetLayout",
    "PowerpackInnerWidgetLayout",
    "PowerpackInnerWidgets",
    "PowerpackRelationships",
    "PowerpackResponse",
    "PowerpackResponseLinks",
    "PowerpackTemplateVariable",
    "PowerpacksResponseMeta",
    "PowerpacksResponseMetaPagination",
    "PrintReportRequest",
    "PrintReportRequestAttributes",
    "PrintReportRequestData",
    "PrintReportResponse",
    "PrintReportResponseAttributes",
    "PrintReportResponseData",
    "PrintReportType",
    "RelationshipToOrganization",
    "RelationshipToOrganizationData",
    "RelationshipToOrganizations",
    "RelationshipToRoleData",
    "RelationshipToRoles",
    "RelationshipToUser",
    "RelationshipToUserData",
    "RelationshipToUsers",
    "ReportScheduleAuthor",
    "ReportScheduleAuthorAttributes",
    "ReportScheduleAuthorRelationship",
    "ReportScheduleAuthorRelationshipData",
    "ReportScheduleAuthorType",
    "ReportScheduleCreateRequest",
    "ReportScheduleCreateRequestAttributes",
    "ReportScheduleCreateRequestData",
    "ReportScheduleDeliveryFormat",
    "ReportScheduleIncludedResource",
    "ReportScheduleIncludedResourceType",
    "ReportScheduleIndexTemplateVariable",
    "ReportScheduleListResourceRelationship",
    "ReportScheduleListResourceRelationshipData",
    "ReportScheduleListResponse",
    "ReportScheduleListResponseAttributes",
    "ReportScheduleListResponseData",
    "ReportScheduleListResponseLinks",
    "ReportScheduleListResponseMeta",
    "ReportScheduleListResponsePagination",
    "ReportScheduleListResponsePaginationType",
    "ReportScheduleListResponseRelationships",
    "ReportSchedulePatchRequest",
    "ReportSchedulePatchRequestAttributes",
    "ReportSchedulePatchRequestData",
    "ReportScheduleResource",
    "ReportScheduleResourceAttributes",
    "ReportScheduleResourceType",
    "ReportScheduleResponse",
    "ReportScheduleResponseAttributes",
    "ReportScheduleResponseAttributesDeliveryFormat",
    "ReportScheduleResponseData",
    "ReportScheduleResponseRelationships",
    "ReportScheduleStatus",
    "ReportScheduleTemplateVariable",
    "ReportScheduleToggleRequest",
    "ReportScheduleToggleRequestAttributes",
    "ReportScheduleToggleRequestData",
    "ReportScheduleType",
    "RolesType",
    "SecureEmbedCreateRequest",
    "SecureEmbedCreateRequestAttributes",
    "SecureEmbedCreateRequestData",
    "SecureEmbedCreateResponse",
    "SecureEmbedCreateResponseAttributes",
    "SecureEmbedCreateResponseData",
    "SecureEmbedCreateResponseType",
    "SecureEmbedGetResponse",
    "SecureEmbedGetResponseAttributes",
    "SecureEmbedGetResponseData",
    "SecureEmbedGetResponseType",
    "SecureEmbedGlobalTime",
    "SecureEmbedGlobalTimeLiveSpan",
    "SecureEmbedRequestType",
    "SecureEmbedSelectableTemplateVariable",
    "SecureEmbedShareType",
    "SecureEmbedStatus",
    "SecureEmbedUpdateRequest",
    "SecureEmbedUpdateRequestAttributes",
    "SecureEmbedUpdateRequestData",
    "SecureEmbedUpdateRequestType",
    "SecureEmbedUpdateResponse",
    "SecureEmbedUpdateResponseAttributes",
    "SecureEmbedUpdateResponseData",
    "SecureEmbedUpdateResponseType",
    "SecureEmbedViewingPreferences",
    "SecureEmbedViewingPreferencesTheme",
    "SharedDashboardGlobalTime",
    "SharedDashboardIncluded",
    "SharedDashboardIncludedDashboard",
    "SharedDashboardIncludedDashboardAttributes",
    "SharedDashboardIncludedDashboardType",
    "SharedDashboardIncludedUser",
    "SharedDashboardIncludedUserAttributes",
    "SharedDashboardInvitee",
    "SharedDashboardRelationshipDashboard",
    "SharedDashboardRelationshipDashboardData",
    "SharedDashboardRelationshipSharer",
    "SharedDashboardRelationships",
    "SharedDashboardResponse",
    "SharedDashboardResponseAttributes",
    "SharedDashboardSelectableTemplateVariable",
    "SharedDashboardShareType",
    "SharedDashboardStatus",
    "SharedDashboardType",
    "SharedDashboardViewingPreferences",
    "SharedDashboardViewingPreferencesTheme",
    "StegadographyGetWidgetsRequest",
    "StegadographyGetWidgetsResponse",
    "StegadographyWidget",
    "StegadographyWidgetAttributes",
    "StegadographyWidgetType",
    "TimeseriesAnomalyInvestigationAnomaly",
    "TimeseriesAnomalyInvestigationAnomalyFinding",
    "TimeseriesAnomalyInvestigationAnomalyFindingType",
    "TimeseriesAnomalyInvestigationAnomalyType",
    "TimeseriesAnomalyInvestigationCompleteStatus",
    "TimeseriesAnomalyInvestigationConfigurationSource",
    "TimeseriesAnomalyInvestigationDataSource",
    "TimeseriesAnomalyInvestigationDetection",
    "TimeseriesAnomalyInvestigationFinding",
    "TimeseriesAnomalyInvestigationFindingSynonym",
    "TimeseriesAnomalyInvestigationFindingTag",
    "TimeseriesAnomalyInvestigationFormula",
    "TimeseriesAnomalyInvestigationFormulaLimit",
    "TimeseriesAnomalyInvestigationFormulaLimitOrder",
    "TimeseriesAnomalyInvestigationInfluenceType",
    "TimeseriesAnomalyInvestigationInfluentialTagFinding",
    "TimeseriesAnomalyInvestigationInfluentialTagFindingType",
    "TimeseriesAnomalyInvestigationInterval",
    "TimeseriesAnomalyInvestigationMaximumDeviation",
    "TimeseriesAnomalyInvestigationMetaType",
    "TimeseriesAnomalyInvestigationMetricQuery",
    "TimeseriesAnomalyInvestigationQueryExecutionStatus",
    "TimeseriesAnomalyInvestigationQueryStatus",
    "TimeseriesAnomalyInvestigationRequest",
    "TimeseriesAnomalyInvestigationRequestAttributes",
    "TimeseriesAnomalyInvestigationRequestData",
    "TimeseriesAnomalyInvestigationResponse",
    "TimeseriesAnomalyInvestigationResponseAttributes",
    "TimeseriesAnomalyInvestigationResponseData",
    "TimeseriesAnomalyInvestigationResponseID",
    "TimeseriesAnomalyInvestigationResponseMeta",
    "TimeseriesAnomalyInvestigationResult",
    "TimeseriesAnomalyInvestigationResultsWarning",
    "TimeseriesAnomalyInvestigationSeries",
    "TimeseriesAnomalyInvestigationTagAnalysis",
    "TimeseriesAnomalyInvestigationTagAnalysisStatus",
    "TimeseriesAnomalyInvestigationTimeseriesRequest",
    "TimeseriesAnomalyInvestigationType",
    "User",
    "UserAttributes",
    "UserRelationshipData",
    "UserResourceType",
    "UserResponseRelationships",
    "UsersType",
    "WidgetAnnotationsMap",
    "WidgetLiveSpan",
]
