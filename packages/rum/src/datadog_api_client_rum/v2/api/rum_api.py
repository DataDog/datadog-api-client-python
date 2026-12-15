# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

import collections
from typing import Any, Dict, List, Union

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_core.model_utils import (
    set_attribute_from_path,
    get_attribute_from_path,
    UnsetType,
    unset,
    UUID,
)
from datadog_api_client_rum.v2.model.rum_analytics_aggregate_response import RUMAnalyticsAggregateResponse
from datadog_api_client_rum.v2.model.rum_aggregate_request import RUMAggregateRequest
from datadog_api_client_rum.v2.model.rum_applications_response import RUMApplicationsResponse
from datadog_api_client_rum.v2.model.rum_event_processing_state import RUMEventProcessingState
from datadog_api_client_rum.v2.model.rum_product_analytics_retention_state import RUMProductAnalyticsRetentionState
from datadog_api_client_rum.v2.model.rum_application_response import RUMApplicationResponse
from datadog_api_client_rum.v2.model.rum_application_create_request import RUMApplicationCreateRequest
from datadog_api_client_rum.v2.model.rum_geo_ip_processing_response import RUMGeoIPProcessingResponse
from datadog_api_client_rum.v2.model.rum_geo_ip_processing_update_request import RUMGeoIPProcessingUpdateRequest
from datadog_api_client_rum.v2.model.rum_application_update_request import RUMApplicationUpdateRequest
from datadog_api_client_rum.v2.model.rum_events_response import RUMEventsResponse
from datadog_api_client_rum.v2.model.rum_sort import RUMSort
from datadog_api_client_rum.v2.model.rum_event import RUMEvent
from datadog_api_client_rum.v2.model.rum_search_events_request import RUMSearchEventsRequest
from datadog_api_client_rum.v2.model.rum_timeseries_response import RUMTimeseriesResponse
from datadog_api_client_rum.v2.model.rum_timeseries_name import RUMTimeseriesName
from datadog_api_client_rum.v2.model.rum_timeseries_aggregate_response import RUMTimeseriesAggregateResponse
from datadog_api_client_rum.v2.model.rum_timeseries_aggregation import RUMTimeseriesAggregation
from datadog_api_client_rum.v2.model.sourcemaps_response import SourcemapsResponse
from datadog_api_client_rum.v2.model.sourcemap_map_kind import SourcemapMapKind
from datadog_api_client_rum.v2.model.sourcemap_symbol_type import SourcemapSymbolType
from datadog_api_client_rum.v2.model.sourcemap_file_response import SourcemapFileResponse
from datadog_api_client_rum.v2.model.list_sourcemaps_response import ListSourcemapsResponse
from datadog_api_client_rum.v2.model.sourcemap_search_by import SourcemapSearchBy
from datadog_api_client_rum.v2.model.service_repository_info_response import ServiceRepositoryInfoResponse
from datadog_api_client_rum.v2.model.service_repository_info_request import ServiceRepositoryInfoRequest
from datadog_api_client_rum.version import __version__

_USER_AGENT = package_user_agent("rum", __version__)


class RUMApi:
    """
    Manage your Real User Monitoring (RUM) applications, and search or aggregate your RUM events over HTTP. See the `RUM & Session Replay page <https://docs.datadoghq.com/real_user_monitoring/>`_ for more information.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._aggregate_rum_events_endpoint = _Endpoint(
            settings={
                "response_type": (RUMAnalyticsAggregateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/analytics/aggregate",
                "operation_id": "aggregate_rum_events",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (RUMAggregateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._aggregate_rum_timeseries_endpoint = _Endpoint(
            settings={
                "response_type": (RUMTimeseriesAggregateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/query/timeseries/aggregate",
                "operation_id": "aggregate_rum_timeseries",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "session_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "session_id",
                    "location": "query",
                },
                "application_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "application_id",
                    "location": "query",
                },
                "timeseries_name": {
                    "required": True,
                    "openapi_types": (RUMTimeseriesName,),
                    "attribute": "timeseries_name",
                    "location": "query",
                },
                "_from": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "from",
                    "location": "query",
                },
                "to": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "to",
                    "location": "query",
                },
                "aggregations": {
                    "required": True,
                    "validation": {
                        "min_items": 1,
                    },
                    "openapi_types": ([RUMTimeseriesAggregation],),
                    "attribute": "aggregations",
                    "location": "query",
                    "collection_format": "csv",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._create_rum_application_endpoint = _Endpoint(
            settings={
                "response_type": (RUMApplicationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications",
                "operation_id": "create_rum_application",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (RUMApplicationCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_rum_application_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{id}",
                "operation_id": "delete_rum_application",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_sourcemaps_endpoint = _Endpoint(
            settings={
                "response_type": (SourcemapsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/sourcemaps",
                "operation_id": "delete_sourcemaps",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "mapkind": {
                    "required": True,
                    "openapi_types": (SourcemapMapKind,),
                    "attribute": "mapkind",
                    "location": "query",
                },
                "symbol_type": {
                    "openapi_types": (SourcemapSymbolType,),
                    "attribute": "symbol_type",
                    "location": "query",
                },
                "dry_run": {
                    "required": True,
                    "openapi_types": (bool,),
                    "attribute": "dry_run",
                    "location": "query",
                },
                "filter_service": {
                    "openapi_types": ([str],),
                    "attribute": "filter[service]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_version": {
                    "openapi_types": ([str],),
                    "attribute": "filter[version]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_variant": {
                    "openapi_types": ([str],),
                    "attribute": "filter[variant]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_id": {
                    "openapi_types": ([str],),
                    "attribute": "filter[id]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_build_id": {
                    "openapi_types": ([str],),
                    "attribute": "filter[build_id]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_uuid": {
                    "openapi_types": ([str],),
                    "attribute": "filter[uuid]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_platform": {
                    "openapi_types": ([str],),
                    "attribute": "filter[platform]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_build_number": {
                    "openapi_types": ([str],),
                    "attribute": "filter[build_number]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_bundle_name": {
                    "openapi_types": ([str],),
                    "attribute": "filter[bundle_name]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_arch": {
                    "openapi_types": ([str],),
                    "attribute": "filter[arch]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_symbol_source": {
                    "openapi_types": ([str],),
                    "attribute": "filter[symbol_source]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_origin": {
                    "openapi_types": ([str],),
                    "attribute": "filter[origin]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_origin_version": {
                    "openapi_types": ([str],),
                    "attribute": "filter[origin_version]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_filename": {
                    "openapi_types": (str,),
                    "attribute": "filter[filename]",
                    "location": "query",
                },
                "filter_debug_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[debug_id]",
                    "location": "query",
                },
                "filter_gnu_build_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[gnu_build_id]",
                    "location": "query",
                },
                "filter_go_build_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[go_build_id]",
                    "location": "query",
                },
                "filter_file_hash": {
                    "openapi_types": (str,),
                    "attribute": "filter[file_hash]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_rum_application_endpoint = _Endpoint(
            settings={
                "response_type": (RUMApplicationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{id}",
                "operation_id": "get_rum_application",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_rum_applications_endpoint = _Endpoint(
            settings={
                "response_type": (RUMApplicationsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications",
                "operation_id": "get_rum_applications",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_rum_enabled": {
                    "openapi_types": (bool,),
                    "attribute": "filter[rum_enabled]",
                    "location": "query",
                },
                "filter_product_analytics_enabled": {
                    "openapi_types": (bool,),
                    "attribute": "filter[product_analytics_enabled]",
                    "location": "query",
                },
                "filter_error_focused_mode_enabled": {
                    "openapi_types": (bool,),
                    "attribute": "filter[error_focused_mode_enabled]",
                    "location": "query",
                },
                "filter_remote_config_enabled": {
                    "openapi_types": (bool,),
                    "attribute": "filter[remote_config_enabled]",
                    "location": "query",
                },
                "filter_rum_event_processing_state": {
                    "openapi_types": (RUMEventProcessingState,),
                    "attribute": "filter[rum_event_processing_state]",
                    "location": "query",
                },
                "filter_product_analytics_retention_state": {
                    "openapi_types": (RUMProductAnalyticsRetentionState,),
                    "attribute": "filter[product_analytics_retention_state]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_rum_geo_ip_processing_endpoint = _Endpoint(
            settings={
                "response_type": (RUMGeoIPProcessingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/geoip_processing",
                "operation_id": "get_rum_geo_ip_processing",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_service_repository_info_endpoint = _Endpoint(
            settings={
                "response_type": (ServiceRepositoryInfoResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/sourcemaps/service_repository_info",
                "operation_id": "get_service_repository_info",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ServiceRepositoryInfoRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._get_sourcemaps_endpoint = _Endpoint(
            settings={
                "response_type": (SourcemapFileResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/sourcemaps",
                "operation_id": "get_sourcemaps",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "debug_id": {
                    "openapi_types": (UUID,),
                    "attribute": "debug_id",
                    "location": "query",
                },
                "filename": {
                    "openapi_types": (str,),
                    "attribute": "filename",
                    "location": "query",
                },
                "service": {
                    "openapi_types": (str,),
                    "attribute": "service",
                    "location": "query",
                },
                "version": {
                    "openapi_types": (str,),
                    "attribute": "version",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_rum_events_endpoint = _Endpoint(
            settings={
                "response_type": (RUMEventsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/events",
                "operation_id": "list_rum_events",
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
                    "openapi_types": (str,),
                    "attribute": "filter[from]",
                    "location": "query",
                },
                "filter_to": {
                    "openapi_types": (str,),
                    "attribute": "filter[to]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (RUMSort,),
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

        self._list_sourcemaps_endpoint = _Endpoint(
            settings={
                "response_type": (ListSourcemapsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/sourcemaps/list",
                "operation_id": "list_sourcemaps",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "search_by": {
                    "openapi_types": (SourcemapSearchBy,),
                    "attribute": "search_by",
                    "location": "query",
                },
                "mapkind": {
                    "openapi_types": (SourcemapMapKind,),
                    "attribute": "mapkind",
                    "location": "query",
                },
                "symbol_type": {
                    "openapi_types": (SourcemapSymbolType,),
                    "attribute": "symbol_type",
                    "location": "query",
                },
                "page_after": {
                    "openapi_types": (str,),
                    "attribute": "page[after]",
                    "location": "query",
                },
                "page_size": {
                    "validation": {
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
                "filter_service": {
                    "openapi_types": ([str],),
                    "attribute": "filter[service]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_version": {
                    "openapi_types": ([str],),
                    "attribute": "filter[version]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_variant": {
                    "openapi_types": ([str],),
                    "attribute": "filter[variant]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_id": {
                    "openapi_types": ([str],),
                    "attribute": "filter[id]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_build_id": {
                    "openapi_types": ([str],),
                    "attribute": "filter[build_id]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_uuid": {
                    "openapi_types": ([str],),
                    "attribute": "filter[uuid]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_platform": {
                    "openapi_types": ([str],),
                    "attribute": "filter[platform]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_build_number": {
                    "openapi_types": ([str],),
                    "attribute": "filter[build_number]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_bundle_name": {
                    "openapi_types": ([str],),
                    "attribute": "filter[bundle_name]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_arch": {
                    "openapi_types": ([str],),
                    "attribute": "filter[arch]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_symbol_source": {
                    "openapi_types": ([str],),
                    "attribute": "filter[symbol_source]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_origin": {
                    "openapi_types": ([str],),
                    "attribute": "filter[origin]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_origin_version": {
                    "openapi_types": ([str],),
                    "attribute": "filter[origin_version]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_filename": {
                    "openapi_types": (str,),
                    "attribute": "filter[filename]",
                    "location": "query",
                },
                "filter_debug_id": {
                    "openapi_types": (UUID,),
                    "attribute": "filter[debug_id]",
                    "location": "query",
                },
                "filter_gnu_build_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[gnu_build_id]",
                    "location": "query",
                },
                "filter_go_build_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[go_build_id]",
                    "location": "query",
                },
                "filter_file_hash": {
                    "openapi_types": (str,),
                    "attribute": "filter[file_hash]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._query_rum_timeseries_endpoint = _Endpoint(
            settings={
                "response_type": (RUMTimeseriesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/query/timeseries",
                "operation_id": "query_rum_timeseries",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "session_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "session_id",
                    "location": "query",
                },
                "application_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "application_id",
                    "location": "query",
                },
                "timeseries_name": {
                    "required": True,
                    "openapi_types": (RUMTimeseriesName,),
                    "attribute": "timeseries_name",
                    "location": "query",
                },
                "_from": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "from",
                    "location": "query",
                },
                "to": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "to",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._restore_sourcemaps_endpoint = _Endpoint(
            settings={
                "response_type": (SourcemapsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/sourcemaps/restore",
                "operation_id": "restore_sourcemaps",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "mapkind": {
                    "required": True,
                    "openapi_types": (SourcemapMapKind,),
                    "attribute": "mapkind",
                    "location": "query",
                },
                "symbol_type": {
                    "openapi_types": (SourcemapSymbolType,),
                    "attribute": "symbol_type",
                    "location": "query",
                },
                "dry_run": {
                    "required": True,
                    "openapi_types": (bool,),
                    "attribute": "dry_run",
                    "location": "query",
                },
                "filter_service": {
                    "openapi_types": ([str],),
                    "attribute": "filter[service]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_version": {
                    "openapi_types": ([str],),
                    "attribute": "filter[version]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_variant": {
                    "openapi_types": ([str],),
                    "attribute": "filter[variant]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_id": {
                    "openapi_types": ([str],),
                    "attribute": "filter[id]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_build_id": {
                    "openapi_types": ([str],),
                    "attribute": "filter[build_id]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_uuid": {
                    "openapi_types": ([str],),
                    "attribute": "filter[uuid]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_platform": {
                    "openapi_types": ([str],),
                    "attribute": "filter[platform]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_build_number": {
                    "openapi_types": ([str],),
                    "attribute": "filter[build_number]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_bundle_name": {
                    "openapi_types": ([str],),
                    "attribute": "filter[bundle_name]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_arch": {
                    "openapi_types": ([str],),
                    "attribute": "filter[arch]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_symbol_source": {
                    "openapi_types": ([str],),
                    "attribute": "filter[symbol_source]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_origin": {
                    "openapi_types": ([str],),
                    "attribute": "filter[origin]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_origin_version": {
                    "openapi_types": ([str],),
                    "attribute": "filter[origin_version]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_filename": {
                    "openapi_types": (str,),
                    "attribute": "filter[filename]",
                    "location": "query",
                },
                "filter_debug_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[debug_id]",
                    "location": "query",
                },
                "filter_gnu_build_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[gnu_build_id]",
                    "location": "query",
                },
                "filter_go_build_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[go_build_id]",
                    "location": "query",
                },
                "filter_file_hash": {
                    "openapi_types": (str,),
                    "attribute": "filter[file_hash]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._search_rum_events_endpoint = _Endpoint(
            settings={
                "response_type": (RUMEventsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/events/search",
                "operation_id": "search_rum_events",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (RUMSearchEventsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_rum_application_endpoint = _Endpoint(
            settings={
                "response_type": (RUMApplicationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{id}",
                "operation_id": "update_rum_application",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RUMApplicationUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_rum_geo_ip_processing_endpoint = _Endpoint(
            settings={
                "response_type": (RUMGeoIPProcessingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/geoip_processing",
                "operation_id": "update_rum_geo_ip_processing",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RUMGeoIPProcessingUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def aggregate_rum_events(
        self,
        body: RUMAggregateRequest,
    ) -> RUMAnalyticsAggregateResponse:
        """Aggregate RUM events.

        Aggregate RUM events into buckets of computed metrics and timeseries. Use this endpoint for counts, percentiles, top-N breakdowns, and timeseries. To read individual events, use ``SearchRUMEvents`` or ``ListRUMEvents``.

        ``filter`` selects the events with the `RUM search syntax <https://docs.datadoghq.com/real_user_monitoring/explorer/search_syntax/>`_ and a time range ( ``from`` and ``to`` accept date math such as ``now-15m`` , ISO 8601 dates, and timestamps in milliseconds). Each ``compute`` rule produces one value ( ``type: total`` ) or one list of time points ( ``type: timeseries`` ) per bucket, keyed ``c0`` , ``c1`` , and so on, in the response. Each ``group_by`` rule splits the events into buckets by a facet, returned in ``by``. Use ``histogram`` on a numeric facet to bucket it by ranges.

        :type body: RUMAggregateRequest
        :rtype: RUMAnalyticsAggregateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._aggregate_rum_events_endpoint.call_with_http_info(**kwargs)

    def aggregate_rum_timeseries(
        self,
        session_id: UUID,
        application_id: UUID,
        timeseries_name: RUMTimeseriesName,
        _from: int,
        to: int,
        aggregations: List[RUMTimeseriesAggregation],
    ) -> RUMTimeseriesAggregateResponse:
        """Aggregate RUM session timeseries.

        Compute min, max, avg, and sum over samples for the requested RUM Performance Timeseries signal from one
        RUM application and session within an inclusive time window.

        The count is the number of included timestamps. Empty columns have null aggregation values. Invalid stored
        events and batches with incompatible value columns are skipped. If no valid events match, the result is
        empty. Duplicate timestamps are retained. Permission checks may return legacy string errors in the ``errors``
        array.

        :param session_id: Identifier of the RUM session.
        :type session_id: UUID
        :param application_id: Identifier of the RUM application.
        :type application_id: UUID
        :param timeseries_name: Performance signal to query.
        :type timeseries_name: RUMTimeseriesName
        :param _from: Inclusive window start in Unix milliseconds.
        :type _from: int
        :param to: Inclusive window end in Unix milliseconds. Must be greater than or equal to ``from``.
        :type to: int
        :param aggregations: Comma-separated operations per value column. Surrounding spaces and empty entries are ignored.
        :type aggregations: [RUMTimeseriesAggregation]
        :rtype: RUMTimeseriesAggregateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["session_id"] = session_id

        kwargs["application_id"] = application_id

        kwargs["timeseries_name"] = timeseries_name

        kwargs["_from"] = _from

        kwargs["to"] = to

        kwargs["aggregations"] = aggregations

        return self._aggregate_rum_timeseries_endpoint.call_with_http_info(**kwargs)

    def create_rum_application(
        self,
        body: RUMApplicationCreateRequest,
    ) -> RUMApplicationResponse:
        """Create a new RUM application.

        Create a RUM application in your organization.
        The application ID is generated by Datadog and returned in ``data.attributes.application_id``. A client token is created with the application and returned in ``data.attributes.client_token``. Use both to initialize the RUM SDK.
        The application is created with the default retention filters unless ``create_default_retention_filters`` is ``false``.

        :type body: RUMApplicationCreateRequest
        :rtype: RUMApplicationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_rum_application_endpoint.call_with_http_info(**kwargs)

    def delete_rum_application(
        self,
        id: UUID,
    ) -> None:
        """Delete a RUM application.

        Delete an existing RUM application in your organization.
        The application is disabled and its client token is revoked, so the RUM SDK stops sending events for it. The application cannot be re-enabled through the API, and its application ID cannot be reused.
        Deleting an application with Product Analytics enabled requires the ``product_analytics_apps_write`` permission.

        :param id: ID of the RUM application, returned as ``application_id`` by ``GetRUMApplications`` and ``CreateRUMApplication``.
        :type id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._delete_rum_application_endpoint.call_with_http_info(**kwargs)

    def delete_sourcemaps(
        self,
        mapkind: SourcemapMapKind,
        dry_run: bool,
        *,
        symbol_type: Union[SourcemapSymbolType, UnsetType] = unset,
        filter_service: Union[List[str], UnsetType] = unset,
        filter_version: Union[List[str], UnsetType] = unset,
        filter_variant: Union[List[str], UnsetType] = unset,
        filter_id: Union[List[str], UnsetType] = unset,
        filter_build_id: Union[List[str], UnsetType] = unset,
        filter_uuid: Union[List[str], UnsetType] = unset,
        filter_platform: Union[List[str], UnsetType] = unset,
        filter_build_number: Union[List[str], UnsetType] = unset,
        filter_bundle_name: Union[List[str], UnsetType] = unset,
        filter_arch: Union[List[str], UnsetType] = unset,
        filter_symbol_source: Union[List[str], UnsetType] = unset,
        filter_origin: Union[List[str], UnsetType] = unset,
        filter_origin_version: Union[List[str], UnsetType] = unset,
        filter_filename: Union[str, UnsetType] = unset,
        filter_debug_id: Union[str, UnsetType] = unset,
        filter_gnu_build_id: Union[str, UnsetType] = unset,
        filter_go_build_id: Union[str, UnsetType] = unset,
        filter_file_hash: Union[str, UnsetType] = unset,
    ) -> SourcemapsResponse:
        """Delete source maps.

        Deletes source maps matching the specified filter criteria. Supports
        dry-run mode to preview which source maps would be deleted without
        performing the actual deletion.

        :param mapkind: The type of source map. Valid values are ``js`` , ``jvm`` , ``ios`` ,
            ``react`` , ``flutter`` , ``elf`` , ``ndk`` , ``il2cpp`` , ``wasm`` , ``portable_pdb``.
        :type mapkind: SourcemapMapKind
        :param dry_run: When set to ``true`` , returns the source maps that would be deleted
            without performing the actual deletion. When set to ``false`` ,
            performs the deletion.
        :type dry_run: bool
        :param symbol_type: WASM symbol representation. Only supported for ``mapkind=wasm``.
            Defaults to ``dwarf`` , which requires ``filter[build_id]``. ``sourcemap``
            requires ``filter[service]`` and ``filter[version]``.
        :type symbol_type: SourcemapSymbolType, optional
        :param filter_service: Filter by service names (multiple values allowed). Required for
            ``js`` , ``jvm`` , ``react`` , and ``flutter`` map kinds, and for ``wasm`` with
            ``symbol_type=sourcemap``.
        :type filter_service: [str], optional
        :param filter_version: Filter by version values (multiple values allowed, maximum 10).
            Required for ``js`` , ``jvm`` , ``react`` , and ``flutter`` map kinds, and for
            ``wasm`` with ``symbol_type=sourcemap``.
        :type filter_version: [str], optional
        :param filter_variant: Filter by variant values (multiple values allowed). Supported for ``jvm``.
        :type filter_variant: [str], optional
        :param filter_id: Filter by source map ID values (multiple values allowed). Supported for all map kinds.
        :type filter_id: [str], optional
        :param filter_build_id: Filter by build ID values (multiple values allowed). Supported for ``jvm`` ,
            ``ndk`` , ``il2cpp`` , ``wasm`` , and ``portable_pdb``. Required for ``wasm`` with
            ``symbol_type=dwarf``.
        :type filter_build_id: [str], optional
        :param filter_uuid: Filter by UUID values (multiple values allowed). Supported for ``ios``.
        :type filter_uuid: [str], optional
        :param filter_platform: Filter by platform values (multiple values allowed). Supported for ``react``.
        :type filter_platform: [str], optional
        :param filter_build_number: Filter by build number values (multiple values allowed). Supported for ``react``.
        :type filter_build_number: [str], optional
        :param filter_bundle_name: Filter by bundle name values (multiple values allowed). Supported for ``react``.
        :type filter_bundle_name: [str], optional
        :param filter_arch: Filter by architecture values (multiple values allowed). Supported
            for ``flutter`` , ``elf`` , and ``ndk``.
        :type filter_arch: [str], optional
        :param filter_symbol_source: Filter by symbol source values (multiple values allowed). Supported for ``elf``.
        :type filter_symbol_source: [str], optional
        :param filter_origin: Filter by origin values (multiple values allowed). Supported for ``elf``.
        :type filter_origin: [str], optional
        :param filter_origin_version: Filter by origin version values (multiple values allowed). Supported for ``elf``.
        :type filter_origin_version: [str], optional
        :param filter_filename: Filter by filename (single value). Supported for ``js`` , ``elf`` , ``ndk`` , ``wasm`` , and ``portable_pdb``.
        :type filter_filename: str, optional
        :param filter_debug_id: Filter by debug ID (single value). Supported for ``react``.
        :type filter_debug_id: str, optional
        :param filter_gnu_build_id: Filter by GNU build ID (single value). Supported for ``elf``.
        :type filter_gnu_build_id: str, optional
        :param filter_go_build_id: Filter by Go build ID (single value). Supported for ``elf``.
        :type filter_go_build_id: str, optional
        :param filter_file_hash: Filter by file hash (single value). Supported for ``elf``.
        :type filter_file_hash: str, optional
        :rtype: SourcemapsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["mapkind"] = mapkind

        if symbol_type is not unset:
            kwargs["symbol_type"] = symbol_type

        kwargs["dry_run"] = dry_run

        if filter_service is not unset:
            kwargs["filter_service"] = filter_service

        if filter_version is not unset:
            kwargs["filter_version"] = filter_version

        if filter_variant is not unset:
            kwargs["filter_variant"] = filter_variant

        if filter_id is not unset:
            kwargs["filter_id"] = filter_id

        if filter_build_id is not unset:
            kwargs["filter_build_id"] = filter_build_id

        if filter_uuid is not unset:
            kwargs["filter_uuid"] = filter_uuid

        if filter_platform is not unset:
            kwargs["filter_platform"] = filter_platform

        if filter_build_number is not unset:
            kwargs["filter_build_number"] = filter_build_number

        if filter_bundle_name is not unset:
            kwargs["filter_bundle_name"] = filter_bundle_name

        if filter_arch is not unset:
            kwargs["filter_arch"] = filter_arch

        if filter_symbol_source is not unset:
            kwargs["filter_symbol_source"] = filter_symbol_source

        if filter_origin is not unset:
            kwargs["filter_origin"] = filter_origin

        if filter_origin_version is not unset:
            kwargs["filter_origin_version"] = filter_origin_version

        if filter_filename is not unset:
            kwargs["filter_filename"] = filter_filename

        if filter_debug_id is not unset:
            kwargs["filter_debug_id"] = filter_debug_id

        if filter_gnu_build_id is not unset:
            kwargs["filter_gnu_build_id"] = filter_gnu_build_id

        if filter_go_build_id is not unset:
            kwargs["filter_go_build_id"] = filter_go_build_id

        if filter_file_hash is not unset:
            kwargs["filter_file_hash"] = filter_file_hash

        return self._delete_sourcemaps_endpoint.call_with_http_info(**kwargs)

    def get_rum_application(
        self,
        id: UUID,
    ) -> RUMApplicationResponse:
        """Get a RUM application.

        Get the RUM application with the given ID in your organization.
        Unlike ``GetRUMApplications`` , the response includes the ``client_token`` used to initialize the RUM SDK.

        :param id: ID of the RUM application, returned as ``application_id`` by ``GetRUMApplications`` and ``CreateRUMApplication``.
        :type id: UUID
        :rtype: RUMApplicationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._get_rum_application_endpoint.call_with_http_info(**kwargs)

    def get_rum_applications(
        self,
        *,
        filter_rum_enabled: Union[bool, UnsetType] = unset,
        filter_product_analytics_enabled: Union[bool, UnsetType] = unset,
        filter_error_focused_mode_enabled: Union[bool, UnsetType] = unset,
        filter_remote_config_enabled: Union[bool, UnsetType] = unset,
        filter_rum_event_processing_state: Union[RUMEventProcessingState, UnsetType] = unset,
        filter_product_analytics_retention_state: Union[RUMProductAnalyticsRetentionState, UnsetType] = unset,
    ) -> RUMApplicationsResponse:
        """List all the RUM applications.

        List the enabled RUM applications of your organization. Applications deleted with ``DeleteRUMApplication`` are not returned.
        The response is not paginated and does not include the ``client_token``. Use ``GetRUMApplication`` to retrieve it.
        Use the ``application_id`` of an item as the ``id`` path parameter of the other application operations, and as ``@application.id`` in RUM event queries.

        :param filter_rum_enabled: Only return applications for which RUM event processing is enabled ( ``true`` ) or not ( ``false`` ).
        :type filter_rum_enabled: bool, optional
        :param filter_product_analytics_enabled: Only return applications for which Product Analytics is enabled ( ``true`` ) or not ( ``false`` ).
        :type filter_product_analytics_enabled: bool, optional
        :param filter_error_focused_mode_enabled: Only return applications that run in error-focused mode ( ``true`` ) or not ( ``false`` ).
        :type filter_error_focused_mode_enabled: bool, optional
        :param filter_remote_config_enabled: Only return applications that have an SDK remote configuration ( ``true`` ) or not ( ``false`` ).
        :type filter_remote_config_enabled: bool, optional
        :param filter_rum_event_processing_state: Only return applications with this RUM event processing state.
        :type filter_rum_event_processing_state: RUMEventProcessingState, optional
        :param filter_product_analytics_retention_state: Only return applications with this Product Analytics retention state.
        :type filter_product_analytics_retention_state: RUMProductAnalyticsRetentionState, optional
        :rtype: RUMApplicationsResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_rum_enabled is not unset:
            kwargs["filter_rum_enabled"] = filter_rum_enabled

        if filter_product_analytics_enabled is not unset:
            kwargs["filter_product_analytics_enabled"] = filter_product_analytics_enabled

        if filter_error_focused_mode_enabled is not unset:
            kwargs["filter_error_focused_mode_enabled"] = filter_error_focused_mode_enabled

        if filter_remote_config_enabled is not unset:
            kwargs["filter_remote_config_enabled"] = filter_remote_config_enabled

        if filter_rum_event_processing_state is not unset:
            kwargs["filter_rum_event_processing_state"] = filter_rum_event_processing_state

        if filter_product_analytics_retention_state is not unset:
            kwargs["filter_product_analytics_retention_state"] = filter_product_analytics_retention_state

        return self._get_rum_applications_endpoint.call_with_http_info(**kwargs)

    def get_rum_geo_ip_processing(
        self,
        app_id: UUID,
    ) -> RUMGeoIPProcessingResponse:
        """Get GeoIP processing configuration.

        Get the GeoIP processing configuration of a RUM application, which controls whether the client IP and the geolocation attributes derived from it are removed from collected events.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :rtype: RUMGeoIPProcessingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        return self._get_rum_geo_ip_processing_endpoint.call_with_http_info(**kwargs)

    def get_service_repository_info(
        self,
        body: ServiceRepositoryInfoRequest,
    ) -> ServiceRepositoryInfoResponse:
        """Get service repository information.

        Returns the repository URL and commit SHA associated with a debug ID or a given service and version.
        Provide either ``debug_id`` , or both ``service`` and ``version``. When ``debug_id`` is set, it takes precedence.

        :type body: ServiceRepositoryInfoRequest
        :rtype: ServiceRepositoryInfoResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._get_service_repository_info_endpoint.call_with_http_info(**kwargs)

    def get_sourcemaps(
        self,
        *,
        debug_id: Union[UUID, UnsetType] = unset,
        filename: Union[str, UnsetType] = unset,
        service: Union[str, UnsetType] = unset,
        version: Union[str, UnsetType] = unset,
    ) -> SourcemapFileResponse:
        """Get a JavaScript source map.

        Retrieves the content of a specific JavaScript source map file. Provide either
        ``debug_id`` with a UUID, or all three of ``filename`` , ``service`` , and ``version``.
        When ``debug_id`` is provided, filename, service, and version are not required
        and are ignored.

        **Examples:** the following commands use the US1 API host. Replace the host
        with the API host for your site, and the filename, service, version, and
        debug ID with values from your organization. Use ``--get`` so curl sends the
        parameters in the query string.

        **1. Retrieve a source map by debug ID**

        Provide ``debug_id`` with a UUID. No filename, service, or version is required.

        .. code-block:: bash

           curl -sS --get "https://api.datadoghq.com/api/v2/sourcemaps" \
             -H "Accept: application/json" \
             -H "Authorization: Bearer ${DD_BEARER_TOKEN}" \
             --data-urlencode "debug_id=00000000-0000-4000-8000-000000000001"

        **2. Retrieve a source map by service and version**

        Provide ``filename`` together with ``service`` and ``version``.

        .. code-block:: bash

           curl -sS --get "https://api.datadoghq.com/api/v2/sourcemaps" \
             -H "Accept: application/json" \
             -H "Authorization: Bearer ${DD_BEARER_TOKEN}" \
             --data-urlencode "filename=js/bundle.min.js.map" \
             --data-urlencode "service=my-web-service" \
             --data-urlencode "version=1.0.0"

        :param debug_id: The debug ID of the JavaScript source map, in UUID format. When provided,
            filename, service, and version are not required and are ignored.
        :type debug_id: UUID, optional
        :param filename: The path to the source map file. Required when ``debug_id`` is omitted.
        :type filename: str, optional
        :param service: The service name associated with the source map. Required when ``debug_id`` is omitted.
        :type service: str, optional
        :param version: The version of the service associated with the source map. Required when ``debug_id`` is omitted.
        :type version: str, optional
        :rtype: SourcemapFileResponse
        """
        kwargs: Dict[str, Any] = {}
        if debug_id is not unset:
            kwargs["debug_id"] = debug_id

        if filename is not unset:
            kwargs["filename"] = filename

        if service is not unset:
            kwargs["service"] = service

        if version is not unset:
            kwargs["version"] = version

        return self._get_sourcemaps_endpoint.call_with_http_info(**kwargs)

    def list_rum_events(
        self,
        *,
        filter_query: Union[str, UnsetType] = unset,
        filter_from: Union[str, UnsetType] = unset,
        filter_to: Union[str, UnsetType] = unset,
        sort: Union[RUMSort, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> RUMEventsResponse:
        """Get a list of RUM events.

        Returns the RUM events that match a RUM search query within a time range. Use this endpoint to see your latest RUM events with a simple query. For long filters, use ``SearchRUMEvents``. To compute counts, percentiles, or timeseries, use ``AggregateRUMEvents``.

        The query follows the `RUM search syntax <https://docs.datadoghq.com/real_user_monitoring/explorer/search_syntax/>`_. Without ``filter[from]`` and ``filter[to]`` , the endpoint searches the last 15 minutes.

        `Results are paginated <https://docs.datadoghq.com/logs/guide/collect-multiple-logs-with-pagination>`_ : ``page[limit]`` is at most 1000 (default 10). When more results are available, the response contains ``meta.page.after`` and ``links.next``. Request ``links.next`` , or send ``meta.page.after`` as ``page[cursor]`` with the same other parameters, and repeat until they are absent.

        :param filter_query: Search query following the `RUM search syntax <https://docs.datadoghq.com/real_user_monitoring/explorer/search_syntax/>`_. Defaults to ``*``.
        :type filter_query: str, optional
        :param filter_from: Minimum time for requested events, inclusive. Accepts date math (for example ``now-15m`` ), an ISO 8601 date, or a timestamp in milliseconds. Defaults to ``now-15m``.
        :type filter_from: str, optional
        :param filter_to: Maximum time for requested events. Accepts the same formats as ``filter[from]``. Defaults to ``now``.
        :type filter_to: str, optional
        :param sort: Order of events in results, by event timestamp.
        :type sort: RUMSort, optional
        :param page_cursor: Cursor to get the next page of results, taken from ``meta.page.after`` or ``links.next`` of the previous response. Use it with the same other parameters.
        :type page_cursor: str, optional
        :param page_limit: Maximum number of events in the response. Between 1 and 1000.
        :type page_limit: int, optional
        :rtype: RUMEventsResponse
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

        return self._list_rum_events_endpoint.call_with_http_info(**kwargs)

    def list_rum_events_with_pagination(
        self,
        *,
        filter_query: Union[str, UnsetType] = unset,
        filter_from: Union[str, UnsetType] = unset,
        filter_to: Union[str, UnsetType] = unset,
        sort: Union[RUMSort, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> collections.abc.Iterable[RUMEvent]:
        """Get a list of RUM events.

        Provide a paginated version of :meth:`list_rum_events`, returning all items.

        :param filter_query: Search query following the `RUM search syntax <https://docs.datadoghq.com/real_user_monitoring/explorer/search_syntax/>`_. Defaults to ``*``.
        :type filter_query: str, optional
        :param filter_from: Minimum time for requested events, inclusive. Accepts date math (for example ``now-15m`` ), an ISO 8601 date, or a timestamp in milliseconds. Defaults to ``now-15m``.
        :type filter_from: str, optional
        :param filter_to: Maximum time for requested events. Accepts the same formats as ``filter[from]``. Defaults to ``now``.
        :type filter_to: str, optional
        :param sort: Order of events in results, by event timestamp.
        :type sort: RUMSort, optional
        :param page_cursor: Cursor to get the next page of results, taken from ``meta.page.after`` or ``links.next`` of the previous response. Use it with the same other parameters.
        :type page_cursor: str, optional
        :param page_limit: Maximum number of events in the response. Between 1 and 1000.
        :type page_limit: int, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[RUMEvent]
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
        endpoint = self._list_rum_events_endpoint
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

    def list_sourcemaps(
        self,
        *,
        search_by: Union[SourcemapSearchBy, UnsetType] = unset,
        mapkind: Union[SourcemapMapKind, UnsetType] = unset,
        symbol_type: Union[SourcemapSymbolType, UnsetType] = unset,
        page_after: Union[str, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_service: Union[List[str], UnsetType] = unset,
        filter_version: Union[List[str], UnsetType] = unset,
        filter_variant: Union[List[str], UnsetType] = unset,
        filter_id: Union[List[str], UnsetType] = unset,
        filter_build_id: Union[List[str], UnsetType] = unset,
        filter_uuid: Union[List[str], UnsetType] = unset,
        filter_platform: Union[List[str], UnsetType] = unset,
        filter_build_number: Union[List[str], UnsetType] = unset,
        filter_bundle_name: Union[List[str], UnsetType] = unset,
        filter_arch: Union[List[str], UnsetType] = unset,
        filter_symbol_source: Union[List[str], UnsetType] = unset,
        filter_origin: Union[List[str], UnsetType] = unset,
        filter_origin_version: Union[List[str], UnsetType] = unset,
        filter_filename: Union[str, UnsetType] = unset,
        filter_debug_id: Union[UUID, UnsetType] = unset,
        filter_gnu_build_id: Union[str, UnsetType] = unset,
        filter_go_build_id: Union[str, UnsetType] = unset,
        filter_file_hash: Union[str, UnsetType] = unset,
    ) -> ListSourcemapsResponse:
        """List source maps.

        Retrieves a paginated list of source maps. Send filters as query parameters,
        not in a JSON request body. ``mapkind`` defaults to ``js``.

        For JavaScript source maps, choose one of the three request shapes below.

        **Examples:** the following commands use the US1 API host. Replace the host with
        the API host for your site, and the service, version, debug ID, and cursor with
        values from your organization. Use ``--get`` so curl sends the filters in the query
        string; ``-X GET`` with ``--data-urlencode`` sends them in the request body instead.

        **1. List by service and version**

        Provide both ``filter[service]`` and ``filter[version]`` to search source maps
        indexed by service and version. Omit ``search_by``.

        **Pagination:** prefer cursor pagination. Omit ``page[after]`` and ``page[number]``
        on the first request. To get the next page, pass ``meta.page.next_cursor`` as
        ``page[after]`` , keeping the same filters. Continue until
        ``meta.page.has_more_results`` is ``false``. Do not decode or modify the cursor.
        Legacy page-number pagination is also supported, starting at ``page[number]=1``.

        .. code-block:: bash

           curl -sS --get "https://api.datadoghq.com/api/v2/sourcemaps/list" \
             -H "Accept: application/json" \
             -H "Authorization: Bearer ${DD_BEARER_TOKEN}" \
             --data-urlencode "mapkind=js" \
             --data-urlencode "filter[service]=my-web-service" \
             --data-urlencode "filter[version]=1.0.0" \
             --data-urlencode "page[size]=10"

        **2. Find a specific JavaScript debug ID**

        Provide ``filter[debug_id]`` with a UUID. Service and version filters are not
        required. Omit ``search_by``.

        **Pagination:** the lookup returns at most one result, so no pagination is
        needed. ``page[after]`` is not supported.

        .. code-block:: bash

           curl -sS --get "https://api.datadoghq.com/api/v2/sourcemaps/list" \
             -H "Accept: application/json" \
             -H "Authorization: Bearer ${DD_BEARER_TOKEN}" \
             --data-urlencode "mapkind=js" \
             --data-urlencode "filter[debug_id]=00000000-0000-4000-8000-000000000001"

        **3. Browse source maps indexed by debug ID**

        Set ``search_by=debug_id`` without specifying a debug ID. Do not send service,
        version, or filename filters in this mode.

        **Pagination:** this mode requires cursor pagination; ``page[number]`` is not
        supported. Omit ``page[after]`` on the first request. To get the next page, pass
        ``meta.page.next_cursor`` as ``page[after]`` , keeping the same search mode and
        filters. Continue until ``meta.page.has_more_results`` is ``false``. Do not decode
        or modify the cursor.

        First page:

        .. code-block:: bash

           curl -sS --get "https://api.datadoghq.com/api/v2/sourcemaps/list" \
             -H "Accept: application/json" \
             -H "Authorization: Bearer ${DD_BEARER_TOKEN}" \
             --data-urlencode "mapkind=js" \
             --data-urlencode "search_by=debug_id" \
             --data-urlencode "page[size]=10"

        Next page:

        .. code-block:: bash

           curl -sS --get "https://api.datadoghq.com/api/v2/sourcemaps/list" \
             -H "Accept: application/json" \
             -H "Authorization: Bearer ${DD_BEARER_TOKEN}" \
             --data-urlencode "mapkind=js" \
             --data-urlencode "search_by=debug_id" \
             --data-urlencode "page[size]=10" \
             --data-urlencode "page[after]=<meta.page.next_cursor>"

        For other map kinds, use ``page[number]`` , starting at 1.

        :param search_by: Set to ``debug_id`` to browse JavaScript source maps indexed by debug ID.
            Only supported for ``mapkind=js``. Omit for service/version searches or a
            specific ``filter[debug_id]`` lookup. In debug-ID browse mode, service,
            version, and filename filters are not supported.
        :type search_by: SourcemapSearchBy, optional
        :param mapkind: The type of source map. Defaults to ``js``.
        :type mapkind: SourcemapMapKind, optional
        :param symbol_type: WASM symbol representation. Only supported for ``mapkind=wasm``.
            Defaults to ``dwarf`` , which requires ``filter[build_id]``. ``sourcemap``
            requires ``filter[service]`` and ``filter[version]``.
        :type symbol_type: SourcemapSymbolType, optional
        :param page_after: Cursor for the next page of a JavaScript listing. Use the value from
            ``meta.page.next_cursor`` and keep the same search mode and filters.
            Omit on the first request. Not supported for other map kinds or for
            a specific ``filter[debug_id]`` lookup without ``search_by=debug_id``.
        :type page_after: str, optional
        :param page_size: The number of results per page. Defaults to 100. Must be at least 1; values above 1000 are capped at 1000.
        :type page_size: int, optional
        :param page_number: Legacy page number, starting from 1. Prefer ``page[after]`` for JavaScript
            listings. Not supported with ``search_by=debug_id``. Other map kinds
            default to page 1 when pagination parameters are omitted.
        :type page_number: int, optional
        :param filter_service: Filter by service names (multiple values allowed). Required for
            ``jvm`` , ``react`` , and ``flutter`` map kinds, and for ``wasm`` with
            ``symbol_type=sourcemap``. Also required for ``js`` unless
            searching by ``filter[debug_id]`` or browsing with ``search_by=debug_id``.
        :type filter_service: [str], optional
        :param filter_version: Filter by version values (multiple values allowed). Required for
            ``jvm`` , ``react`` , and ``flutter`` map kinds, and for ``wasm`` with
            ``symbol_type=sourcemap``. Also required for ``js`` unless
            searching by ``filter[debug_id]`` or browsing with ``search_by=debug_id``.
        :type filter_version: [str], optional
        :param filter_variant: Filter by variant values (multiple values allowed). Supported for ``jvm``.
        :type filter_variant: [str], optional
        :param filter_id: Filter by source map ID values (multiple values allowed). Supported for all map kinds.
        :type filter_id: [str], optional
        :param filter_build_id: Filter by build ID values (multiple values allowed). Supported for ``jvm`` ,
            ``ndk`` , ``il2cpp`` , ``wasm`` , and ``portable_pdb``. Required for ``wasm`` with
            ``symbol_type=dwarf``.
        :type filter_build_id: [str], optional
        :param filter_uuid: Filter by UUID values (multiple values allowed). Supported for ``ios``.
        :type filter_uuid: [str], optional
        :param filter_platform: Filter by platform values (multiple values allowed). Supported for ``react``.
        :type filter_platform: [str], optional
        :param filter_build_number: Filter by build number values (multiple values allowed). Supported for ``react``.
        :type filter_build_number: [str], optional
        :param filter_bundle_name: Filter by bundle name values (multiple values allowed). Supported for ``react``.
        :type filter_bundle_name: [str], optional
        :param filter_arch: Filter by architecture values (multiple values allowed). Supported
            for ``flutter`` , ``elf`` , and ``ndk``.
        :type filter_arch: [str], optional
        :param filter_symbol_source: Filter by symbol source values (multiple values allowed). Supported for ``elf``.
        :type filter_symbol_source: [str], optional
        :param filter_origin: Filter by origin values (multiple values allowed). Supported for ``elf``.
        :type filter_origin: [str], optional
        :param filter_origin_version: Filter by origin version values (multiple values allowed). Supported for ``elf``.
        :type filter_origin_version: [str], optional
        :param filter_filename: Filter by filename (single value). Supported for ``js`` , ``elf`` , ``ndk`` , ``wasm`` , and ``portable_pdb``.
        :type filter_filename: str, optional
        :param filter_debug_id: Filter by a single debug ID in UUID format. Supported for ``js`` and ``react``.
            For ``js`` , the lookup returns at most one result and does not require
            service/version filters. For ``react`` , service/version filters remain required.
        :type filter_debug_id: UUID, optional
        :param filter_gnu_build_id: Filter by GNU build ID (single value). Supported for ``elf``.
        :type filter_gnu_build_id: str, optional
        :param filter_go_build_id: Filter by Go build ID (single value). Supported for ``elf``.
        :type filter_go_build_id: str, optional
        :param filter_file_hash: Filter by file hash (single value). Supported for ``elf``.
        :type filter_file_hash: str, optional
        :rtype: ListSourcemapsResponse
        """
        kwargs: Dict[str, Any] = {}
        if search_by is not unset:
            kwargs["search_by"] = search_by

        if mapkind is not unset:
            kwargs["mapkind"] = mapkind

        if symbol_type is not unset:
            kwargs["symbol_type"] = symbol_type

        if page_after is not unset:
            kwargs["page_after"] = page_after

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_service is not unset:
            kwargs["filter_service"] = filter_service

        if filter_version is not unset:
            kwargs["filter_version"] = filter_version

        if filter_variant is not unset:
            kwargs["filter_variant"] = filter_variant

        if filter_id is not unset:
            kwargs["filter_id"] = filter_id

        if filter_build_id is not unset:
            kwargs["filter_build_id"] = filter_build_id

        if filter_uuid is not unset:
            kwargs["filter_uuid"] = filter_uuid

        if filter_platform is not unset:
            kwargs["filter_platform"] = filter_platform

        if filter_build_number is not unset:
            kwargs["filter_build_number"] = filter_build_number

        if filter_bundle_name is not unset:
            kwargs["filter_bundle_name"] = filter_bundle_name

        if filter_arch is not unset:
            kwargs["filter_arch"] = filter_arch

        if filter_symbol_source is not unset:
            kwargs["filter_symbol_source"] = filter_symbol_source

        if filter_origin is not unset:
            kwargs["filter_origin"] = filter_origin

        if filter_origin_version is not unset:
            kwargs["filter_origin_version"] = filter_origin_version

        if filter_filename is not unset:
            kwargs["filter_filename"] = filter_filename

        if filter_debug_id is not unset:
            kwargs["filter_debug_id"] = filter_debug_id

        if filter_gnu_build_id is not unset:
            kwargs["filter_gnu_build_id"] = filter_gnu_build_id

        if filter_go_build_id is not unset:
            kwargs["filter_go_build_id"] = filter_go_build_id

        if filter_file_hash is not unset:
            kwargs["filter_file_hash"] = filter_file_hash

        return self._list_sourcemaps_endpoint.call_with_http_info(**kwargs)

    def query_rum_timeseries(
        self,
        session_id: UUID,
        application_id: UUID,
        timeseries_name: RUMTimeseriesName,
        _from: int,
        to: int,
    ) -> RUMTimeseriesResponse:
        """Query RUM session timeseries.

        Return samples for the requested RUM Performance Timeseries signal from one RUM application and session
        within an inclusive time window.

        The value columns are aligned with timestamps returned as decimal strings in Unix nanoseconds to preserve
        browser precision. Invalid stored events and batches with incompatible value columns are skipped. If no valid
        events match, the result is empty. Duplicate timestamps are retained. Permission checks may return legacy
        string errors in the ``errors`` array.

        :param session_id: Identifier of the RUM session.
        :type session_id: UUID
        :param application_id: Identifier of the RUM application.
        :type application_id: UUID
        :param timeseries_name: Performance signal to query.
        :type timeseries_name: RUMTimeseriesName
        :param _from: Inclusive window start in Unix milliseconds.
        :type _from: int
        :param to: Inclusive window end in Unix milliseconds. Must be greater than or equal to ``from``.
        :type to: int
        :rtype: RUMTimeseriesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["session_id"] = session_id

        kwargs["application_id"] = application_id

        kwargs["timeseries_name"] = timeseries_name

        kwargs["_from"] = _from

        kwargs["to"] = to

        return self._query_rum_timeseries_endpoint.call_with_http_info(**kwargs)

    def restore_sourcemaps(
        self,
        mapkind: SourcemapMapKind,
        dry_run: bool,
        *,
        symbol_type: Union[SourcemapSymbolType, UnsetType] = unset,
        filter_service: Union[List[str], UnsetType] = unset,
        filter_version: Union[List[str], UnsetType] = unset,
        filter_variant: Union[List[str], UnsetType] = unset,
        filter_id: Union[List[str], UnsetType] = unset,
        filter_build_id: Union[List[str], UnsetType] = unset,
        filter_uuid: Union[List[str], UnsetType] = unset,
        filter_platform: Union[List[str], UnsetType] = unset,
        filter_build_number: Union[List[str], UnsetType] = unset,
        filter_bundle_name: Union[List[str], UnsetType] = unset,
        filter_arch: Union[List[str], UnsetType] = unset,
        filter_symbol_source: Union[List[str], UnsetType] = unset,
        filter_origin: Union[List[str], UnsetType] = unset,
        filter_origin_version: Union[List[str], UnsetType] = unset,
        filter_filename: Union[str, UnsetType] = unset,
        filter_debug_id: Union[str, UnsetType] = unset,
        filter_gnu_build_id: Union[str, UnsetType] = unset,
        filter_go_build_id: Union[str, UnsetType] = unset,
        filter_file_hash: Union[str, UnsetType] = unset,
    ) -> SourcemapsResponse:
        """Restore source maps.

        Restores previously deleted source maps matching the specified filter
        criteria. Supports dry-run mode to preview which source maps would be
        restored without performing the actual restoration.

        :param mapkind: The type of source map. Valid values are ``js`` , ``jvm`` , ``ios`` ,
            ``react`` , ``flutter`` , ``elf`` , ``ndk`` , ``il2cpp`` , ``wasm`` , ``portable_pdb``.
        :type mapkind: SourcemapMapKind
        :param dry_run: When set to ``true`` , returns the source maps that would be restored
            without performing the actual restoration. When set to ``false`` ,
            performs the restoration.
        :type dry_run: bool
        :param symbol_type: WASM symbol representation. Only supported for ``mapkind=wasm``.
            Defaults to ``dwarf`` , which requires ``filter[build_id]``. ``sourcemap``
            requires ``filter[service]`` and ``filter[version]``.
        :type symbol_type: SourcemapSymbolType, optional
        :param filter_service: Filter by service names (multiple values allowed). Required for
            ``js`` , ``jvm`` , ``react`` , and ``flutter`` map kinds, and for ``wasm`` with
            ``symbol_type=sourcemap``.
        :type filter_service: [str], optional
        :param filter_version: Filter by version values (multiple values allowed, maximum 10).
            Required for ``js`` , ``jvm`` , ``react`` , and ``flutter`` map kinds, and for
            ``wasm`` with ``symbol_type=sourcemap``.
        :type filter_version: [str], optional
        :param filter_variant: Filter by variant values (multiple values allowed). Supported for ``jvm``.
        :type filter_variant: [str], optional
        :param filter_id: Filter by source map ID values (multiple values allowed). Supported for all map kinds.
        :type filter_id: [str], optional
        :param filter_build_id: Filter by build ID values (multiple values allowed). Supported for ``jvm`` ,
            ``ndk`` , ``il2cpp`` , ``wasm`` , and ``portable_pdb``. Required for ``wasm`` with
            ``symbol_type=dwarf``.
        :type filter_build_id: [str], optional
        :param filter_uuid: Filter by UUID values (multiple values allowed). Supported for ``ios``.
        :type filter_uuid: [str], optional
        :param filter_platform: Filter by platform values (multiple values allowed). Supported for ``react``.
        :type filter_platform: [str], optional
        :param filter_build_number: Filter by build number values (multiple values allowed). Supported for ``react``.
        :type filter_build_number: [str], optional
        :param filter_bundle_name: Filter by bundle name values (multiple values allowed). Supported for ``react``.
        :type filter_bundle_name: [str], optional
        :param filter_arch: Filter by architecture values (multiple values allowed). Supported
            for ``flutter`` , ``elf`` , and ``ndk``.
        :type filter_arch: [str], optional
        :param filter_symbol_source: Filter by symbol source values (multiple values allowed). Supported for ``elf``.
        :type filter_symbol_source: [str], optional
        :param filter_origin: Filter by origin values (multiple values allowed). Supported for ``elf``.
        :type filter_origin: [str], optional
        :param filter_origin_version: Filter by origin version values (multiple values allowed). Supported for ``elf``.
        :type filter_origin_version: [str], optional
        :param filter_filename: Filter by filename (single value). Supported for ``js`` , ``elf`` , ``ndk`` , ``wasm`` , and ``portable_pdb``.
        :type filter_filename: str, optional
        :param filter_debug_id: Filter by debug ID (single value). Supported for ``react``.
        :type filter_debug_id: str, optional
        :param filter_gnu_build_id: Filter by GNU build ID (single value). Supported for ``elf``.
        :type filter_gnu_build_id: str, optional
        :param filter_go_build_id: Filter by Go build ID (single value). Supported for ``elf``.
        :type filter_go_build_id: str, optional
        :param filter_file_hash: Filter by file hash (single value). Supported for ``elf``.
        :type filter_file_hash: str, optional
        :rtype: SourcemapsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["mapkind"] = mapkind

        if symbol_type is not unset:
            kwargs["symbol_type"] = symbol_type

        kwargs["dry_run"] = dry_run

        if filter_service is not unset:
            kwargs["filter_service"] = filter_service

        if filter_version is not unset:
            kwargs["filter_version"] = filter_version

        if filter_variant is not unset:
            kwargs["filter_variant"] = filter_variant

        if filter_id is not unset:
            kwargs["filter_id"] = filter_id

        if filter_build_id is not unset:
            kwargs["filter_build_id"] = filter_build_id

        if filter_uuid is not unset:
            kwargs["filter_uuid"] = filter_uuid

        if filter_platform is not unset:
            kwargs["filter_platform"] = filter_platform

        if filter_build_number is not unset:
            kwargs["filter_build_number"] = filter_build_number

        if filter_bundle_name is not unset:
            kwargs["filter_bundle_name"] = filter_bundle_name

        if filter_arch is not unset:
            kwargs["filter_arch"] = filter_arch

        if filter_symbol_source is not unset:
            kwargs["filter_symbol_source"] = filter_symbol_source

        if filter_origin is not unset:
            kwargs["filter_origin"] = filter_origin

        if filter_origin_version is not unset:
            kwargs["filter_origin_version"] = filter_origin_version

        if filter_filename is not unset:
            kwargs["filter_filename"] = filter_filename

        if filter_debug_id is not unset:
            kwargs["filter_debug_id"] = filter_debug_id

        if filter_gnu_build_id is not unset:
            kwargs["filter_gnu_build_id"] = filter_gnu_build_id

        if filter_go_build_id is not unset:
            kwargs["filter_go_build_id"] = filter_go_build_id

        if filter_file_hash is not unset:
            kwargs["filter_file_hash"] = filter_file_hash

        return self._restore_sourcemaps_endpoint.call_with_http_info(**kwargs)

    def search_rum_events(
        self,
        body: RUMSearchEventsRequest,
    ) -> RUMEventsResponse:
        """Search RUM events.

        Returns the RUM events that match a RUM search query within a time range, as a list of individual events. Use this endpoint when the filter is too long for a query string, or to set ``options``. To compute counts, percentiles, or timeseries instead of reading events, use ``AggregateRUMEvents``.

        The query follows the `RUM search syntax <https://docs.datadoghq.com/real_user_monitoring/explorer/search_syntax/>`_. ``filter.from`` and ``filter.to`` accept date math ( ``now-15m`` ), ISO 8601 dates, and timestamps in milliseconds.

        `Results are paginated <https://docs.datadoghq.com/logs/guide/collect-multiple-logs-with-pagination>`_ : ``page.limit`` is at most 1000 (default 10). When more results are available, the response contains ``meta.page.after``. Send it as ``page.cursor`` , with the same ``filter`` and ``sort`` , to get the next page, and repeat until ``meta.page.after`` is absent.

        :type body: RUMSearchEventsRequest
        :rtype: RUMEventsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._search_rum_events_endpoint.call_with_http_info(**kwargs)

    def search_rum_events_with_pagination(
        self,
        body: RUMSearchEventsRequest,
    ) -> collections.abc.Iterable[RUMEvent]:
        """Search RUM events.

        Provide a paginated version of :meth:`search_rum_events`, returning all items.

        :type body: RUMSearchEventsRequest

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[RUMEvent]
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        local_page_size = get_attribute_from_path(kwargs, "body.page.limit", 10)
        endpoint = self._search_rum_events_endpoint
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

    def update_rum_application(
        self,
        id: UUID,
        body: RUMApplicationUpdateRequest,
    ) -> RUMApplicationResponse:
        """Update a RUM application.

        Update the RUM application with the given ID in your organization.
        This is a partial update: only the attributes present in the request are changed. ``data.id`` must match the ``id`` path parameter.

        :param id: ID of the RUM application, returned as ``application_id`` by ``GetRUMApplications`` and ``CreateRUMApplication``.
        :type id: UUID
        :type body: RUMApplicationUpdateRequest
        :rtype: RUMApplicationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        kwargs["body"] = body

        return self._update_rum_application_endpoint.call_with_http_info(**kwargs)

    def update_rum_geo_ip_processing(
        self,
        app_id: UUID,
        body: RUMGeoIPProcessingUpdateRequest,
    ) -> RUMGeoIPProcessingResponse:
        """Update GeoIP processing configuration.

        Update the GeoIP processing configuration of a RUM application.
        This is a partial update: only the attributes present in the request are changed. ``data.type`` must be ``rum_geoip_processing`` and ``data.id`` must match the ``app_id`` path parameter, otherwise ``409`` is returned. ``409`` is also returned when the RUM pipelines of the organization change during the update: retry the request. The error ``detail`` tells the two cases apart.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :param body: The new GeoIP processing configuration.
        :type body: RUMGeoIPProcessingUpdateRequest
        :rtype: RUMGeoIPProcessingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        kwargs["body"] = body

        return self._update_rum_geo_ip_processing_endpoint.call_with_http_info(**kwargs)
