from datadog_api_client_logs.v2.model.api_error_response import APIErrorResponse
from datadog_api_client_logs.v2.model.archive_search_create_rehydration import ArchiveSearchCreateRehydration
from datadog_api_client_logs.v2.model.archive_search_create_request import ArchiveSearchCreateRequest
from datadog_api_client_logs.v2.model.archive_search_create_request_attributes import (
    ArchiveSearchCreateRequestAttributes,
)
from datadog_api_client_logs.v2.model.archive_search_create_request_data import ArchiveSearchCreateRequestData
from datadog_api_client_logs.v2.model.archive_search_list_response import ArchiveSearchListResponse
from datadog_api_client_logs.v2.model.archive_search_list_response_meta import ArchiveSearchListResponseMeta
from datadog_api_client_logs.v2.model.archive_search_rehydrate_request import ArchiveSearchRehydrateRequest
from datadog_api_client_logs.v2.model.archive_search_rehydrate_request_attributes import (
    ArchiveSearchRehydrateRequestAttributes,
)
from datadog_api_client_logs.v2.model.archive_search_rehydrate_request_data import ArchiveSearchRehydrateRequestData
from datadog_api_client_logs.v2.model.archive_search_rehydrate_request_rehydration import (
    ArchiveSearchRehydrateRequestRehydration,
)
from datadog_api_client_logs.v2.model.archive_search_rehydration import ArchiveSearchRehydration
from datadog_api_client_logs.v2.model.archive_search_rehydration_tier import ArchiveSearchRehydrationTier
from datadog_api_client_logs.v2.model.archive_search_response import ArchiveSearchResponse
from datadog_api_client_logs.v2.model.archive_search_response_attributes import ArchiveSearchResponseAttributes
from datadog_api_client_logs.v2.model.archive_search_response_data import ArchiveSearchResponseData
from datadog_api_client_logs.v2.model.archive_search_status import ArchiveSearchStatus
from datadog_api_client_logs.v2.model.archive_search_type import ArchiveSearchType
from datadog_api_client_logs.v2.model.content_encoding import ContentEncoding
from datadog_api_client_logs.v2.model.custom_destination_attribute_tags_restriction_list_type import (
    CustomDestinationAttributeTagsRestrictionListType,
)
from datadog_api_client_logs.v2.model.custom_destination_create_request import CustomDestinationCreateRequest
from datadog_api_client_logs.v2.model.custom_destination_create_request_attributes import (
    CustomDestinationCreateRequestAttributes,
)
from datadog_api_client_logs.v2.model.custom_destination_create_request_definition import (
    CustomDestinationCreateRequestDefinition,
)
from datadog_api_client_logs.v2.model.custom_destination_elasticsearch_destination_auth import (
    CustomDestinationElasticsearchDestinationAuth,
)
from datadog_api_client_logs.v2.model.custom_destination_forward_destination import CustomDestinationForwardDestination
from datadog_api_client_logs.v2.model.custom_destination_forward_destination_elasticsearch import (
    CustomDestinationForwardDestinationElasticsearch,
)
from datadog_api_client_logs.v2.model.custom_destination_forward_destination_elasticsearch_type import (
    CustomDestinationForwardDestinationElasticsearchType,
)
from datadog_api_client_logs.v2.model.custom_destination_forward_destination_http import (
    CustomDestinationForwardDestinationHttp,
)
from datadog_api_client_logs.v2.model.custom_destination_forward_destination_http_type import (
    CustomDestinationForwardDestinationHttpType,
)
from datadog_api_client_logs.v2.model.custom_destination_forward_destination_microsoft_sentinel import (
    CustomDestinationForwardDestinationMicrosoftSentinel,
)
from datadog_api_client_logs.v2.model.custom_destination_forward_destination_microsoft_sentinel_type import (
    CustomDestinationForwardDestinationMicrosoftSentinelType,
)
from datadog_api_client_logs.v2.model.custom_destination_forward_destination_splunk import (
    CustomDestinationForwardDestinationSplunk,
)
from datadog_api_client_logs.v2.model.custom_destination_forward_destination_splunk_type import (
    CustomDestinationForwardDestinationSplunkType,
)
from datadog_api_client_logs.v2.model.custom_destination_http_destination_auth import (
    CustomDestinationHttpDestinationAuth,
)
from datadog_api_client_logs.v2.model.custom_destination_http_destination_auth_basic import (
    CustomDestinationHttpDestinationAuthBasic,
)
from datadog_api_client_logs.v2.model.custom_destination_http_destination_auth_basic_type import (
    CustomDestinationHttpDestinationAuthBasicType,
)
from datadog_api_client_logs.v2.model.custom_destination_http_destination_auth_custom_header import (
    CustomDestinationHttpDestinationAuthCustomHeader,
)
from datadog_api_client_logs.v2.model.custom_destination_http_destination_auth_custom_header_type import (
    CustomDestinationHttpDestinationAuthCustomHeaderType,
)
from datadog_api_client_logs.v2.model.custom_destination_response import CustomDestinationResponse
from datadog_api_client_logs.v2.model.custom_destination_response_attributes import CustomDestinationResponseAttributes
from datadog_api_client_logs.v2.model.custom_destination_response_definition import CustomDestinationResponseDefinition
from datadog_api_client_logs.v2.model.custom_destination_response_elasticsearch_destination_auth import (
    CustomDestinationResponseElasticsearchDestinationAuth,
)
from datadog_api_client_logs.v2.model.custom_destination_response_forward_destination import (
    CustomDestinationResponseForwardDestination,
)
from datadog_api_client_logs.v2.model.custom_destination_response_forward_destination_elasticsearch import (
    CustomDestinationResponseForwardDestinationElasticsearch,
)
from datadog_api_client_logs.v2.model.custom_destination_response_forward_destination_elasticsearch_type import (
    CustomDestinationResponseForwardDestinationElasticsearchType,
)
from datadog_api_client_logs.v2.model.custom_destination_response_forward_destination_http import (
    CustomDestinationResponseForwardDestinationHttp,
)
from datadog_api_client_logs.v2.model.custom_destination_response_forward_destination_http_type import (
    CustomDestinationResponseForwardDestinationHttpType,
)
from datadog_api_client_logs.v2.model.custom_destination_response_forward_destination_microsoft_sentinel import (
    CustomDestinationResponseForwardDestinationMicrosoftSentinel,
)
from datadog_api_client_logs.v2.model.custom_destination_response_forward_destination_microsoft_sentinel_type import (
    CustomDestinationResponseForwardDestinationMicrosoftSentinelType,
)
from datadog_api_client_logs.v2.model.custom_destination_response_forward_destination_splunk import (
    CustomDestinationResponseForwardDestinationSplunk,
)
from datadog_api_client_logs.v2.model.custom_destination_response_forward_destination_splunk_type import (
    CustomDestinationResponseForwardDestinationSplunkType,
)
from datadog_api_client_logs.v2.model.custom_destination_response_http_destination_auth import (
    CustomDestinationResponseHttpDestinationAuth,
)
from datadog_api_client_logs.v2.model.custom_destination_response_http_destination_auth_basic import (
    CustomDestinationResponseHttpDestinationAuthBasic,
)
from datadog_api_client_logs.v2.model.custom_destination_response_http_destination_auth_basic_type import (
    CustomDestinationResponseHttpDestinationAuthBasicType,
)
from datadog_api_client_logs.v2.model.custom_destination_response_http_destination_auth_custom_header import (
    CustomDestinationResponseHttpDestinationAuthCustomHeader,
)
from datadog_api_client_logs.v2.model.custom_destination_response_http_destination_auth_custom_header_type import (
    CustomDestinationResponseHttpDestinationAuthCustomHeaderType,
)
from datadog_api_client_logs.v2.model.custom_destination_type import CustomDestinationType
from datadog_api_client_logs.v2.model.custom_destination_update_request import CustomDestinationUpdateRequest
from datadog_api_client_logs.v2.model.custom_destination_update_request_attributes import (
    CustomDestinationUpdateRequestAttributes,
)
from datadog_api_client_logs.v2.model.custom_destination_update_request_definition import (
    CustomDestinationUpdateRequestDefinition,
)
from datadog_api_client_logs.v2.model.custom_destinations_response import CustomDestinationsResponse
from datadog_api_client_logs.v2.model.http_log import HTTPLog
from datadog_api_client_logs.v2.model.http_log_error import HTTPLogError
from datadog_api_client_logs.v2.model.http_log_errors import HTTPLogErrors
from datadog_api_client_logs.v2.model.http_log_item import HTTPLogItem
from datadog_api_client_logs.v2.model.jsonapi_error_item import JSONAPIErrorItem
from datadog_api_client_logs.v2.model.jsonapi_error_item_source import JSONAPIErrorItemSource
from datadog_api_client_logs.v2.model.jsonapi_error_response import JSONAPIErrorResponse
from datadog_api_client_logs.v2.model.log import Log
from datadog_api_client_logs.v2.model.log_attributes import LogAttributes
from datadog_api_client_logs.v2.model.log_type import LogType
from datadog_api_client_logs.v2.model.logs_aggregate_bucket import LogsAggregateBucket
from datadog_api_client_logs.v2.model.logs_aggregate_bucket_value import LogsAggregateBucketValue
from datadog_api_client_logs.v2.model.logs_aggregate_bucket_value_timeseries import LogsAggregateBucketValueTimeseries
from datadog_api_client_logs.v2.model.logs_aggregate_bucket_value_timeseries_point import (
    LogsAggregateBucketValueTimeseriesPoint,
)
from datadog_api_client_logs.v2.model.logs_aggregate_request import LogsAggregateRequest
from datadog_api_client_logs.v2.model.logs_aggregate_request_page import LogsAggregateRequestPage
from datadog_api_client_logs.v2.model.logs_aggregate_response import LogsAggregateResponse
from datadog_api_client_logs.v2.model.logs_aggregate_response_data import LogsAggregateResponseData
from datadog_api_client_logs.v2.model.logs_aggregate_response_status import LogsAggregateResponseStatus
from datadog_api_client_logs.v2.model.logs_aggregate_sort import LogsAggregateSort
from datadog_api_client_logs.v2.model.logs_aggregate_sort_type import LogsAggregateSortType
from datadog_api_client_logs.v2.model.logs_aggregation_function import LogsAggregationFunction
from datadog_api_client_logs.v2.model.logs_archive import LogsArchive
from datadog_api_client_logs.v2.model.logs_archive_attributes import LogsArchiveAttributes
from datadog_api_client_logs.v2.model.logs_archive_attributes_compression_method import (
    LogsArchiveAttributesCompressionMethod,
)
from datadog_api_client_logs.v2.model.logs_archive_create_request import LogsArchiveCreateRequest
from datadog_api_client_logs.v2.model.logs_archive_create_request_attributes import LogsArchiveCreateRequestAttributes
from datadog_api_client_logs.v2.model.logs_archive_create_request_definition import LogsArchiveCreateRequestDefinition
from datadog_api_client_logs.v2.model.logs_archive_create_request_destination import LogsArchiveCreateRequestDestination
from datadog_api_client_logs.v2.model.logs_archive_definition import LogsArchiveDefinition
from datadog_api_client_logs.v2.model.logs_archive_destination import LogsArchiveDestination
from datadog_api_client_logs.v2.model.logs_archive_destination_azure import LogsArchiveDestinationAzure
from datadog_api_client_logs.v2.model.logs_archive_destination_azure_type import LogsArchiveDestinationAzureType
from datadog_api_client_logs.v2.model.logs_archive_destination_gcs import LogsArchiveDestinationGCS
from datadog_api_client_logs.v2.model.logs_archive_destination_gcs_type import LogsArchiveDestinationGCSType
from datadog_api_client_logs.v2.model.logs_archive_destination_s3 import LogsArchiveDestinationS3
from datadog_api_client_logs.v2.model.logs_archive_destination_s3_type import LogsArchiveDestinationS3Type
from datadog_api_client_logs.v2.model.logs_archive_encryption_s3 import LogsArchiveEncryptionS3
from datadog_api_client_logs.v2.model.logs_archive_encryption_s3_type import LogsArchiveEncryptionS3Type
from datadog_api_client_logs.v2.model.logs_archive_integration_azure import LogsArchiveIntegrationAzure
from datadog_api_client_logs.v2.model.logs_archive_integration_gcs import LogsArchiveIntegrationGCS
from datadog_api_client_logs.v2.model.logs_archive_integration_s3 import LogsArchiveIntegrationS3
from datadog_api_client_logs.v2.model.logs_archive_integration_s3_access_key import LogsArchiveIntegrationS3AccessKey
from datadog_api_client_logs.v2.model.logs_archive_integration_s3_role import LogsArchiveIntegrationS3Role
from datadog_api_client_logs.v2.model.logs_archive_order import LogsArchiveOrder
from datadog_api_client_logs.v2.model.logs_archive_order_attributes import LogsArchiveOrderAttributes
from datadog_api_client_logs.v2.model.logs_archive_order_definition import LogsArchiveOrderDefinition
from datadog_api_client_logs.v2.model.logs_archive_order_definition_type import LogsArchiveOrderDefinitionType
from datadog_api_client_logs.v2.model.logs_archive_state import LogsArchiveState
from datadog_api_client_logs.v2.model.logs_archive_storage_class_s3_type import LogsArchiveStorageClassS3Type
from datadog_api_client_logs.v2.model.logs_archives import LogsArchives
from datadog_api_client_logs.v2.model.logs_compute import LogsCompute
from datadog_api_client_logs.v2.model.logs_compute_type import LogsComputeType
from datadog_api_client_logs.v2.model.logs_group_by import LogsGroupBy
from datadog_api_client_logs.v2.model.logs_group_by_histogram import LogsGroupByHistogram
from datadog_api_client_logs.v2.model.logs_group_by_missing import LogsGroupByMissing
from datadog_api_client_logs.v2.model.logs_group_by_total import LogsGroupByTotal
from datadog_api_client_logs.v2.model.logs_list_request import LogsListRequest
from datadog_api_client_logs.v2.model.logs_list_request_page import LogsListRequestPage
from datadog_api_client_logs.v2.model.logs_list_response import LogsListResponse
from datadog_api_client_logs.v2.model.logs_list_response_links import LogsListResponseLinks
from datadog_api_client_logs.v2.model.logs_metric_compute import LogsMetricCompute
from datadog_api_client_logs.v2.model.logs_metric_compute_aggregation_type import LogsMetricComputeAggregationType
from datadog_api_client_logs.v2.model.logs_metric_create_attributes import LogsMetricCreateAttributes
from datadog_api_client_logs.v2.model.logs_metric_create_data import LogsMetricCreateData
from datadog_api_client_logs.v2.model.logs_metric_create_request import LogsMetricCreateRequest
from datadog_api_client_logs.v2.model.logs_metric_filter import LogsMetricFilter
from datadog_api_client_logs.v2.model.logs_metric_group_by import LogsMetricGroupBy
from datadog_api_client_logs.v2.model.logs_metric_response import LogsMetricResponse
from datadog_api_client_logs.v2.model.logs_metric_response_attributes import LogsMetricResponseAttributes
from datadog_api_client_logs.v2.model.logs_metric_response_compute import LogsMetricResponseCompute
from datadog_api_client_logs.v2.model.logs_metric_response_compute_aggregation_type import (
    LogsMetricResponseComputeAggregationType,
)
from datadog_api_client_logs.v2.model.logs_metric_response_data import LogsMetricResponseData
from datadog_api_client_logs.v2.model.logs_metric_response_filter import LogsMetricResponseFilter
from datadog_api_client_logs.v2.model.logs_metric_response_group_by import LogsMetricResponseGroupBy
from datadog_api_client_logs.v2.model.logs_metric_type import LogsMetricType
from datadog_api_client_logs.v2.model.logs_metric_update_attributes import LogsMetricUpdateAttributes
from datadog_api_client_logs.v2.model.logs_metric_update_compute import LogsMetricUpdateCompute
from datadog_api_client_logs.v2.model.logs_metric_update_data import LogsMetricUpdateData
from datadog_api_client_logs.v2.model.logs_metric_update_request import LogsMetricUpdateRequest
from datadog_api_client_logs.v2.model.logs_metrics_response import LogsMetricsResponse
from datadog_api_client_logs.v2.model.logs_query_filter import LogsQueryFilter
from datadog_api_client_logs.v2.model.logs_query_options import LogsQueryOptions
from datadog_api_client_logs.v2.model.logs_response_metadata import LogsResponseMetadata
from datadog_api_client_logs.v2.model.logs_response_metadata_page import LogsResponseMetadataPage
from datadog_api_client_logs.v2.model.logs_restriction_queries_type import LogsRestrictionQueriesType
from datadog_api_client_logs.v2.model.logs_sort import LogsSort
from datadog_api_client_logs.v2.model.logs_sort_order import LogsSortOrder
from datadog_api_client_logs.v2.model.logs_storage_tier import LogsStorageTier
from datadog_api_client_logs.v2.model.logs_warning import LogsWarning
from datadog_api_client_logs.v2.model.pagination import Pagination
from datadog_api_client_logs.v2.model.permissions_type import PermissionsType
from datadog_api_client_logs.v2.model.relationship_to_permission_data import RelationshipToPermissionData
from datadog_api_client_logs.v2.model.relationship_to_permissions import RelationshipToPermissions
from datadog_api_client_logs.v2.model.relationship_to_role import RelationshipToRole
from datadog_api_client_logs.v2.model.relationship_to_role_data import RelationshipToRoleData
from datadog_api_client_logs.v2.model.relationship_to_roles import RelationshipToRoles
from datadog_api_client_logs.v2.model.response_meta_attributes import ResponseMetaAttributes
from datadog_api_client_logs.v2.model.restriction_query_attributes import RestrictionQueryAttributes
from datadog_api_client_logs.v2.model.restriction_query_create_attributes import RestrictionQueryCreateAttributes
from datadog_api_client_logs.v2.model.restriction_query_create_data import RestrictionQueryCreateData
from datadog_api_client_logs.v2.model.restriction_query_create_payload import RestrictionQueryCreatePayload
from datadog_api_client_logs.v2.model.restriction_query_list_response import RestrictionQueryListResponse
from datadog_api_client_logs.v2.model.restriction_query_response_included_item import (
    RestrictionQueryResponseIncludedItem,
)
from datadog_api_client_logs.v2.model.restriction_query_role import RestrictionQueryRole
from datadog_api_client_logs.v2.model.restriction_query_role_attribute import RestrictionQueryRoleAttribute
from datadog_api_client_logs.v2.model.restriction_query_roles_response import RestrictionQueryRolesResponse
from datadog_api_client_logs.v2.model.restriction_query_update_attributes import RestrictionQueryUpdateAttributes
from datadog_api_client_logs.v2.model.restriction_query_update_data import RestrictionQueryUpdateData
from datadog_api_client_logs.v2.model.restriction_query_update_payload import RestrictionQueryUpdatePayload
from datadog_api_client_logs.v2.model.restriction_query_with_relationships import RestrictionQueryWithRelationships
from datadog_api_client_logs.v2.model.restriction_query_with_relationships_response import (
    RestrictionQueryWithRelationshipsResponse,
)
from datadog_api_client_logs.v2.model.restriction_query_without_relationships import (
    RestrictionQueryWithoutRelationships,
)
from datadog_api_client_logs.v2.model.restriction_query_without_relationships_response import (
    RestrictionQueryWithoutRelationshipsResponse,
)
from datadog_api_client_logs.v2.model.role import Role
from datadog_api_client_logs.v2.model.role_attributes import RoleAttributes
from datadog_api_client_logs.v2.model.role_response_relationships import RoleResponseRelationships
from datadog_api_client_logs.v2.model.roles_response import RolesResponse
from datadog_api_client_logs.v2.model.roles_type import RolesType
from datadog_api_client_logs.v2.model.user_relationships import UserRelationships

__all__ = [
    "APIErrorResponse",
    "ArchiveSearchCreateRehydration",
    "ArchiveSearchCreateRequest",
    "ArchiveSearchCreateRequestAttributes",
    "ArchiveSearchCreateRequestData",
    "ArchiveSearchListResponse",
    "ArchiveSearchListResponseMeta",
    "ArchiveSearchRehydrateRequest",
    "ArchiveSearchRehydrateRequestAttributes",
    "ArchiveSearchRehydrateRequestData",
    "ArchiveSearchRehydrateRequestRehydration",
    "ArchiveSearchRehydration",
    "ArchiveSearchRehydrationTier",
    "ArchiveSearchResponse",
    "ArchiveSearchResponseAttributes",
    "ArchiveSearchResponseData",
    "ArchiveSearchStatus",
    "ArchiveSearchType",
    "ContentEncoding",
    "CustomDestinationAttributeTagsRestrictionListType",
    "CustomDestinationCreateRequest",
    "CustomDestinationCreateRequestAttributes",
    "CustomDestinationCreateRequestDefinition",
    "CustomDestinationElasticsearchDestinationAuth",
    "CustomDestinationForwardDestination",
    "CustomDestinationForwardDestinationElasticsearch",
    "CustomDestinationForwardDestinationElasticsearchType",
    "CustomDestinationForwardDestinationHttp",
    "CustomDestinationForwardDestinationHttpType",
    "CustomDestinationForwardDestinationMicrosoftSentinel",
    "CustomDestinationForwardDestinationMicrosoftSentinelType",
    "CustomDestinationForwardDestinationSplunk",
    "CustomDestinationForwardDestinationSplunkType",
    "CustomDestinationHttpDestinationAuth",
    "CustomDestinationHttpDestinationAuthBasic",
    "CustomDestinationHttpDestinationAuthBasicType",
    "CustomDestinationHttpDestinationAuthCustomHeader",
    "CustomDestinationHttpDestinationAuthCustomHeaderType",
    "CustomDestinationResponse",
    "CustomDestinationResponseAttributes",
    "CustomDestinationResponseDefinition",
    "CustomDestinationResponseElasticsearchDestinationAuth",
    "CustomDestinationResponseForwardDestination",
    "CustomDestinationResponseForwardDestinationElasticsearch",
    "CustomDestinationResponseForwardDestinationElasticsearchType",
    "CustomDestinationResponseForwardDestinationHttp",
    "CustomDestinationResponseForwardDestinationHttpType",
    "CustomDestinationResponseForwardDestinationMicrosoftSentinel",
    "CustomDestinationResponseForwardDestinationMicrosoftSentinelType",
    "CustomDestinationResponseForwardDestinationSplunk",
    "CustomDestinationResponseForwardDestinationSplunkType",
    "CustomDestinationResponseHttpDestinationAuth",
    "CustomDestinationResponseHttpDestinationAuthBasic",
    "CustomDestinationResponseHttpDestinationAuthBasicType",
    "CustomDestinationResponseHttpDestinationAuthCustomHeader",
    "CustomDestinationResponseHttpDestinationAuthCustomHeaderType",
    "CustomDestinationType",
    "CustomDestinationUpdateRequest",
    "CustomDestinationUpdateRequestAttributes",
    "CustomDestinationUpdateRequestDefinition",
    "CustomDestinationsResponse",
    "HTTPLog",
    "HTTPLogError",
    "HTTPLogErrors",
    "HTTPLogItem",
    "JSONAPIErrorItem",
    "JSONAPIErrorItemSource",
    "JSONAPIErrorResponse",
    "Log",
    "LogAttributes",
    "LogType",
    "LogsAggregateBucket",
    "LogsAggregateBucketValue",
    "LogsAggregateBucketValueTimeseries",
    "LogsAggregateBucketValueTimeseriesPoint",
    "LogsAggregateRequest",
    "LogsAggregateRequestPage",
    "LogsAggregateResponse",
    "LogsAggregateResponseData",
    "LogsAggregateResponseStatus",
    "LogsAggregateSort",
    "LogsAggregateSortType",
    "LogsAggregationFunction",
    "LogsArchive",
    "LogsArchiveAttributes",
    "LogsArchiveAttributesCompressionMethod",
    "LogsArchiveCreateRequest",
    "LogsArchiveCreateRequestAttributes",
    "LogsArchiveCreateRequestDefinition",
    "LogsArchiveCreateRequestDestination",
    "LogsArchiveDefinition",
    "LogsArchiveDestination",
    "LogsArchiveDestinationAzure",
    "LogsArchiveDestinationAzureType",
    "LogsArchiveDestinationGCS",
    "LogsArchiveDestinationGCSType",
    "LogsArchiveDestinationS3",
    "LogsArchiveDestinationS3Type",
    "LogsArchiveEncryptionS3",
    "LogsArchiveEncryptionS3Type",
    "LogsArchiveIntegrationAzure",
    "LogsArchiveIntegrationGCS",
    "LogsArchiveIntegrationS3",
    "LogsArchiveIntegrationS3AccessKey",
    "LogsArchiveIntegrationS3Role",
    "LogsArchiveOrder",
    "LogsArchiveOrderAttributes",
    "LogsArchiveOrderDefinition",
    "LogsArchiveOrderDefinitionType",
    "LogsArchiveState",
    "LogsArchiveStorageClassS3Type",
    "LogsArchives",
    "LogsCompute",
    "LogsComputeType",
    "LogsGroupBy",
    "LogsGroupByHistogram",
    "LogsGroupByMissing",
    "LogsGroupByTotal",
    "LogsListRequest",
    "LogsListRequestPage",
    "LogsListResponse",
    "LogsListResponseLinks",
    "LogsMetricCompute",
    "LogsMetricComputeAggregationType",
    "LogsMetricCreateAttributes",
    "LogsMetricCreateData",
    "LogsMetricCreateRequest",
    "LogsMetricFilter",
    "LogsMetricGroupBy",
    "LogsMetricResponse",
    "LogsMetricResponseAttributes",
    "LogsMetricResponseCompute",
    "LogsMetricResponseComputeAggregationType",
    "LogsMetricResponseData",
    "LogsMetricResponseFilter",
    "LogsMetricResponseGroupBy",
    "LogsMetricType",
    "LogsMetricUpdateAttributes",
    "LogsMetricUpdateCompute",
    "LogsMetricUpdateData",
    "LogsMetricUpdateRequest",
    "LogsMetricsResponse",
    "LogsQueryFilter",
    "LogsQueryOptions",
    "LogsResponseMetadata",
    "LogsResponseMetadataPage",
    "LogsRestrictionQueriesType",
    "LogsSort",
    "LogsSortOrder",
    "LogsStorageTier",
    "LogsWarning",
    "Pagination",
    "PermissionsType",
    "RelationshipToPermissionData",
    "RelationshipToPermissions",
    "RelationshipToRole",
    "RelationshipToRoleData",
    "RelationshipToRoles",
    "ResponseMetaAttributes",
    "RestrictionQueryAttributes",
    "RestrictionQueryCreateAttributes",
    "RestrictionQueryCreateData",
    "RestrictionQueryCreatePayload",
    "RestrictionQueryListResponse",
    "RestrictionQueryResponseIncludedItem",
    "RestrictionQueryRole",
    "RestrictionQueryRoleAttribute",
    "RestrictionQueryRolesResponse",
    "RestrictionQueryUpdateAttributes",
    "RestrictionQueryUpdateData",
    "RestrictionQueryUpdatePayload",
    "RestrictionQueryWithRelationships",
    "RestrictionQueryWithRelationshipsResponse",
    "RestrictionQueryWithoutRelationships",
    "RestrictionQueryWithoutRelationshipsResponse",
    "Role",
    "RoleAttributes",
    "RoleResponseRelationships",
    "RolesResponse",
    "RolesType",
    "UserRelationships",
]
