# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, List, Union

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_core.model_utils import (
    datetime,
    UnsetType,
    unset,
    UUID,
)
from datadog_api_client_feature_flags.v2.model.list_feature_flags_response import ListFeatureFlagsResponse
from datadog_api_client_feature_flags.v2.model.feature_flag_production_status import FeatureFlagProductionStatus
from datadog_api_client_feature_flags.v2.model.feature_flag_distribution_channel import FeatureFlagDistributionChannel
from datadog_api_client_feature_flags.v2.model.value_type import ValueType
from datadog_api_client_feature_flags.v2.model.feature_flag_staleness_status import FeatureFlagStalenessStatus
from datadog_api_client_feature_flags.v2.model.feature_flag_response import FeatureFlagResponse
from datadog_api_client_feature_flags.v2.model.feature_flag_creation_source import FeatureFlagCreationSource
from datadog_api_client_feature_flags.v2.model.create_feature_flag_request import CreateFeatureFlagRequest
from datadog_api_client_feature_flags.v2.model.list_environments_response import ListEnvironmentsResponse
from datadog_api_client_feature_flags.v2.model.environment_response import EnvironmentResponse
from datadog_api_client_feature_flags.v2.model.create_environment_request import CreateEnvironmentRequest
from datadog_api_client_feature_flags.v2.model.update_environment_request import UpdateEnvironmentRequest
from datadog_api_client_feature_flags.v2.model.allocation_exposure_schedule_response import (
    AllocationExposureScheduleResponse,
)
from datadog_api_client_feature_flags.v2.model.list_feature_flag_history_response import ListFeatureFlagHistoryResponse
from datadog_api_client_feature_flags.v2.model.saved_filters_list_response import SavedFiltersListResponse
from datadog_api_client_feature_flags.v2.model.saved_filter_response import SavedFilterResponse
from datadog_api_client_feature_flags.v2.model.create_saved_filter_request import CreateSavedFilterRequest
from datadog_api_client_feature_flags.v2.model.patch_saved_filter_request import PatchSavedFilterRequest
from datadog_api_client_feature_flags.v2.model.feature_flag_suggestion_response import FeatureFlagSuggestionResponse
from datadog_api_client_feature_flags.v2.model.approve_flag_suggestion_request import ApproveFlagSuggestionRequest
from datadog_api_client_feature_flags.v2.model.reject_flag_suggestion_request import RejectFlagSuggestionRequest
from datadog_api_client_feature_flags.v2.model.update_feature_flag_request import UpdateFeatureFlagRequest
from datadog_api_client_feature_flags.v2.model.allocation_response import AllocationResponse
from datadog_api_client_feature_flags.v2.model.create_allocations_request import CreateAllocationsRequest
from datadog_api_client_feature_flags.v2.model.list_allocations_response import ListAllocationsResponse
from datadog_api_client_feature_flags.v2.model.overwrite_allocations_request import OverwriteAllocationsRequest
from datadog_api_client_feature_flags.v2.model.update_feature_flag_approvals_request import (
    UpdateFeatureFlagApprovalsRequest,
)
from datadog_api_client_feature_flags.v2.model.create_flag_suggestion_request import CreateFlagSuggestionRequest
from datadog_api_client_feature_flags.v2.model.variant_response import VariantResponse
from datadog_api_client_feature_flags.v2.model.create_variant_request import CreateVariantRequest
from datadog_api_client_feature_flags.v2.model.update_variant_request import UpdateVariantRequest
from datadog_api_client_feature_flags.version import __version__

_USER_AGENT = package_user_agent("feature-flags", __version__)


class FeatureFlagsApi:
    """
    Manage feature flags, environments, and approval suggestions.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._apply_flag_suggestion_endpoint = _Endpoint(
            settings={
                "response_type": (FeatureFlagSuggestionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/suggestions/{suggestion_id}/apply",
                "operation_id": "apply_flag_suggestion",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "suggestion_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "suggestion_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._approve_flag_suggestion_endpoint = _Endpoint(
            settings={
                "response_type": (FeatureFlagSuggestionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/suggestions/{suggestion_id}/approve",
                "operation_id": "approve_flag_suggestion",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "suggestion_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "suggestion_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (ApproveFlagSuggestionRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._archive_feature_flag_endpoint = _Endpoint(
            settings={
                "response_type": (FeatureFlagResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}/archive",
                "operation_id": "archive_feature_flag",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "creation_source": {
                    "openapi_types": (FeatureFlagCreationSource,),
                    "attribute": "creation_source",
                    "location": "query",
                },
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._archive_saved_filter_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/saved-filters/{saved_filter_id}/archive",
                "operation_id": "archive_saved_filter",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "saved_filter_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "saved_filter_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._create_allocations_for_feature_flag_in_environment_endpoint = _Endpoint(
            settings={
                "response_type": (AllocationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}/environments/{environment_id}/allocations",
                "operation_id": "create_allocations_for_feature_flag_in_environment",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
                "environment_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "environment_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateAllocationsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_feature_flag_endpoint = _Endpoint(
            settings={
                "response_type": (FeatureFlagResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags",
                "operation_id": "create_feature_flag",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "creation_source": {
                    "openapi_types": (FeatureFlagCreationSource,),
                    "attribute": "creation_source",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateFeatureFlagRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_feature_flags_environment_endpoint = _Endpoint(
            settings={
                "response_type": (EnvironmentResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/environments",
                "operation_id": "create_feature_flags_environment",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateEnvironmentRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_flag_suggestion_endpoint = _Endpoint(
            settings={
                "response_type": (FeatureFlagSuggestionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}/suggestions",
                "operation_id": "create_flag_suggestion",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateFlagSuggestionRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_saved_filter_endpoint = _Endpoint(
            settings={
                "response_type": (SavedFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/saved-filters",
                "operation_id": "create_saved_filter",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateSavedFilterRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_variant_for_feature_flag_endpoint = _Endpoint(
            settings={
                "response_type": (VariantResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}/variants",
                "operation_id": "create_variant_for_feature_flag",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "creation_source": {
                    "openapi_types": (FeatureFlagCreationSource,),
                    "attribute": "creation_source",
                    "location": "query",
                },
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateVariantRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_feature_flags_environment_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/environments/{environment_id}",
                "operation_id": "delete_feature_flags_environment",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "environment_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "environment_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_flag_suggestion_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/suggestions/{suggestion_id}",
                "operation_id": "delete_flag_suggestion",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "suggestion_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "suggestion_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_variant_from_feature_flag_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}/variants/{variant_id}",
                "operation_id": "delete_variant_from_feature_flag",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "creation_source": {
                    "openapi_types": (FeatureFlagCreationSource,),
                    "attribute": "creation_source",
                    "location": "query",
                },
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
                "variant_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "variant_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._disable_feature_flag_environment_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}/environments/{environment_id}/disable",
                "operation_id": "disable_feature_flag_environment",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
                "environment_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "environment_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._enable_feature_flag_environment_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}/environments/{environment_id}/enable",
                "operation_id": "enable_feature_flag_environment",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
                "environment_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "environment_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._export_feature_flag_history_endpoint = _Endpoint(
            settings={
                "response_type": (str,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/history/export",
                "operation_id": "export_feature_flag_history",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "start_date": {
                    "openapi_types": (datetime,),
                    "attribute": "start_date",
                    "location": "query",
                },
                "end_date": {
                    "openapi_types": (datetime,),
                    "attribute": "end_date",
                    "location": "query",
                },
                "teams": {
                    "openapi_types": ([str],),
                    "attribute": "teams",
                    "location": "query",
                    "collection_format": "multi",
                },
                "tags": {
                    "openapi_types": ([str],),
                    "attribute": "tags",
                    "location": "query",
                    "collection_format": "multi",
                },
                "feature_flag_id": {
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "query",
                },
                "environment_id": {
                    "openapi_types": (UUID,),
                    "attribute": "environment_id",
                    "location": "query",
                },
                "include_suggestion_events": {
                    "openapi_types": (bool,),
                    "attribute": "include_suggestion_events",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["text/csv", "application/json"],
            },
            api_client=api_client,
        )

        self._get_feature_flag_endpoint = _Endpoint(
            settings={
                "response_type": (FeatureFlagResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}",
                "operation_id": "get_feature_flag",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_feature_flags_environment_endpoint = _Endpoint(
            settings={
                "response_type": (EnvironmentResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/environments/{environment_id}",
                "operation_id": "get_feature_flags_environment",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "environment_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "environment_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_flag_suggestion_endpoint = _Endpoint(
            settings={
                "response_type": (FeatureFlagSuggestionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/suggestions/{suggestion_id}",
                "operation_id": "get_flag_suggestion",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "suggestion_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "suggestion_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_saved_filter_endpoint = _Endpoint(
            settings={
                "response_type": (SavedFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/saved-filters/{saved_filter_id}",
                "operation_id": "get_saved_filter",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "saved_filter_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "saved_filter_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_feature_flag_history_endpoint = _Endpoint(
            settings={
                "response_type": (ListFeatureFlagHistoryResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/history",
                "operation_id": "list_feature_flag_history",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "start_date": {
                    "openapi_types": (datetime,),
                    "attribute": "start_date",
                    "location": "query",
                },
                "end_date": {
                    "openapi_types": (datetime,),
                    "attribute": "end_date",
                    "location": "query",
                },
                "teams": {
                    "openapi_types": ([str],),
                    "attribute": "teams",
                    "location": "query",
                    "collection_format": "multi",
                },
                "tags": {
                    "openapi_types": ([str],),
                    "attribute": "tags",
                    "location": "query",
                    "collection_format": "multi",
                },
                "feature_flag_id": {
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "query",
                },
                "environment_id": {
                    "openapi_types": (UUID,),
                    "attribute": "environment_id",
                    "location": "query",
                },
                "include_suggestion_events": {
                    "openapi_types": (bool,),
                    "attribute": "include_suggestion_events",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 50,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_feature_flags_endpoint = _Endpoint(
            settings={
                "response_type": (ListFeatureFlagsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags",
                "operation_id": "list_feature_flags",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "key": {
                    "openapi_types": (str,),
                    "attribute": "key",
                    "location": "query",
                },
                "is_archived": {
                    "openapi_types": (bool,),
                    "attribute": "is_archived",
                    "location": "query",
                },
                "limit": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "limit",
                    "location": "query",
                },
                "offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "offset",
                    "location": "query",
                },
                "tags": {
                    "openapi_types": ([str],),
                    "attribute": "tags",
                    "location": "query",
                    "collection_format": "multi",
                },
                "teams": {
                    "openapi_types": ([str],),
                    "attribute": "teams",
                    "location": "query",
                    "collection_format": "multi",
                },
                "production_status": {
                    "openapi_types": ([FeatureFlagProductionStatus],),
                    "attribute": "production_status",
                    "location": "query",
                    "collection_format": "multi",
                },
                "distribution_channel": {
                    "openapi_types": (FeatureFlagDistributionChannel,),
                    "attribute": "distribution_channel",
                    "location": "query",
                },
                "search": {
                    "openapi_types": (str,),
                    "attribute": "search",
                    "location": "query",
                },
                "value_type": {
                    "openapi_types": ([ValueType],),
                    "attribute": "value_type",
                    "location": "query",
                    "collection_format": "multi",
                },
                "created_by": {
                    "openapi_types": ([UUID],),
                    "attribute": "created_by",
                    "location": "query",
                    "collection_format": "multi",
                },
                "flag_ids": {
                    "openapi_types": ([UUID],),
                    "attribute": "flag_ids",
                    "location": "query",
                    "collection_format": "multi",
                },
                "staleness_status": {
                    "openapi_types": (FeatureFlagStalenessStatus,),
                    "attribute": "staleness_status",
                    "location": "query",
                },
                "saved_filter_id": {
                    "openapi_types": (UUID,),
                    "attribute": "saved_filter_id",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 50,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_feature_flags_environments_endpoint = _Endpoint(
            settings={
                "response_type": (ListEnvironmentsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/environments",
                "operation_id": "list_feature_flags_environments",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "name": {
                    "openapi_types": (str,),
                    "attribute": "name",
                    "location": "query",
                },
                "key": {
                    "openapi_types": (str,),
                    "attribute": "key",
                    "location": "query",
                },
                "dd_env": {
                    "openapi_types": (str,),
                    "attribute": "dd_env",
                    "location": "query",
                },
                "limit": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "limit",
                    "location": "query",
                },
                "offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "offset",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_saved_filters_endpoint = _Endpoint(
            settings={
                "response_type": (SavedFiltersListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/saved-filters",
                "operation_id": "list_saved_filters",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "search": {
                    "openapi_types": (str,),
                    "attribute": "search",
                    "location": "query",
                },
                "offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "offset",
                    "location": "query",
                },
                "include_archived": {
                    "openapi_types": (bool,),
                    "attribute": "include_archived",
                    "location": "query",
                },
                "include_rules": {
                    "openapi_types": (bool,),
                    "attribute": "include_rules",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._pause_exposure_schedule_endpoint = _Endpoint(
            settings={
                "response_type": (AllocationExposureScheduleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/exposure-schedules/{exposure_schedule_id}/pause",
                "operation_id": "pause_exposure_schedule",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "exposure_schedule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "exposure_schedule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._reject_flag_suggestion_endpoint = _Endpoint(
            settings={
                "response_type": (FeatureFlagSuggestionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/suggestions/{suggestion_id}/reject",
                "operation_id": "reject_flag_suggestion",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "suggestion_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "suggestion_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RejectFlagSuggestionRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._resume_exposure_schedule_endpoint = _Endpoint(
            settings={
                "response_type": (AllocationExposureScheduleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/exposure-schedules/{exposure_schedule_id}/resume",
                "operation_id": "resume_exposure_schedule",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "exposure_schedule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "exposure_schedule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._start_exposure_schedule_endpoint = _Endpoint(
            settings={
                "response_type": (AllocationExposureScheduleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/exposure-schedules/{exposure_schedule_id}/start",
                "operation_id": "start_exposure_schedule",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "exposure_schedule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "exposure_schedule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._stop_exposure_schedule_endpoint = _Endpoint(
            settings={
                "response_type": (AllocationExposureScheduleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/exposure-schedules/{exposure_schedule_id}/stop",
                "operation_id": "stop_exposure_schedule",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "exposure_schedule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "exposure_schedule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._unarchive_feature_flag_endpoint = _Endpoint(
            settings={
                "response_type": (FeatureFlagResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}/unarchive",
                "operation_id": "unarchive_feature_flag",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "creation_source": {
                    "openapi_types": (FeatureFlagCreationSource,),
                    "attribute": "creation_source",
                    "location": "query",
                },
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._update_allocations_for_feature_flag_in_environment_endpoint = _Endpoint(
            settings={
                "response_type": (ListAllocationsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}/environments/{environment_id}/allocations",
                "operation_id": "update_allocations_for_feature_flag_in_environment",
                "http_method": "PUT",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
                "environment_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "environment_id",
                    "location": "path",
                },
                "default_variant_key": {
                    "openapi_types": (str,),
                    "attribute": "default_variant_key",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (OverwriteAllocationsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_feature_flag_endpoint = _Endpoint(
            settings={
                "response_type": (FeatureFlagResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}",
                "operation_id": "update_feature_flag",
                "http_method": "PUT",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "creation_source": {
                    "openapi_types": (FeatureFlagCreationSource,),
                    "attribute": "creation_source",
                    "location": "query",
                },
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UpdateFeatureFlagRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_feature_flag_approvals_endpoint = _Endpoint(
            settings={
                "response_type": (FeatureFlagResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}/require-approval",
                "operation_id": "update_feature_flag_approvals",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UpdateFeatureFlagApprovalsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_feature_flags_environment_endpoint = _Endpoint(
            settings={
                "response_type": (EnvironmentResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/environments/{environment_id}",
                "operation_id": "update_feature_flags_environment",
                "http_method": "PUT",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "environment_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "environment_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UpdateEnvironmentRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_saved_filter_attributes_endpoint = _Endpoint(
            settings={
                "response_type": (SavedFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/saved-filters/{saved_filter_id}",
                "operation_id": "update_saved_filter_attributes",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "saved_filter_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "saved_filter_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (PatchSavedFilterRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_variant_for_feature_flag_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/feature-flags/{feature_flag_id}/variants/{variant_id}",
                "operation_id": "update_variant_for_feature_flag",
                "http_method": "PUT",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "creation_source": {
                    "openapi_types": (FeatureFlagCreationSource,),
                    "attribute": "creation_source",
                    "location": "query",
                },
                "feature_flag_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "feature_flag_id",
                    "location": "path",
                },
                "variant_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "variant_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UpdateVariantRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def apply_flag_suggestion(
        self,
        suggestion_id: UUID,
    ) -> FeatureFlagSuggestionResponse:
        """Apply an approved flag change suggestion.

        Applies a previously approved feature flag change suggestion. Requires contributor or
        editor access to the flag. Pending, rejected, or discarded suggestions return ``409 Conflict``.
        An already applied suggestion also returns ``409 Conflict`` , except that retrying an applied
        experiment action succeeds. This endpoint does not require a request body.

        When an ``ALLOCATIONS`` suggestion is applied, either by this endpoint or by an approval that applies it,
        each exposure schedule with ``autostart`` set to ``true`` , no ``absolute_start_time`` , and no future
        ``scheduled_start_time`` starts at apply time. This includes a schedule that is already running, so a
        suggestion that omits its ``absolute_start_time`` restarts its rollout. If its ``selection_interval_ms`` is
        greater than ``0`` , every step except the last uses that interval. An ``absolute_start_time`` in the
        suggestion is kept, including one set by the allocations request that built the suggestion, so time spent
        waiting for approval counts toward its rollout steps.
        Schedules with ``apm_retention`` , in the suggestion or on the saved schedule, are the exception: apply does
        not start them, and they start only through the exposure schedule start endpoint. When the suggestion omits
        ``apm_retention`` or ``absolute_start_time`` for a saved schedule with ``apm_retention`` , apply keeps the saved
        values, so a running schedule keeps its start, unless the suggestion changes its rollout strategy, which
        stops it.

        :param suggestion_id: The ID of the feature flag change suggestion.
        :type suggestion_id: UUID
        :rtype: FeatureFlagSuggestionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["suggestion_id"] = suggestion_id

        return self._apply_flag_suggestion_endpoint.call_with_http_info(**kwargs)

    def approve_flag_suggestion(
        self,
        suggestion_id: UUID,
        body: ApproveFlagSuggestionRequest,
    ) -> FeatureFlagSuggestionResponse:
        """Approve a flag change suggestion.

        Approves a feature flag change suggestion and applies the change immediately by default.
        Set ``apply`` to ``false`` to approve without applying, then call ``ApplyFlagSuggestion`` later.
        Until it is applied or deleted, an approved suggestion still blocks conflicting changes.
        Requires editor access to the flag or the Feature Flag Approvals Override permission.
        A creator cannot approve their own suggestion unless they have override permission.
        Applied or discarded suggestions return ``409 Conflict``. Retrying approval of an already
        applied experiment action with ``apply`` set to ``true`` succeeds.

        :param suggestion_id: The ID of the feature flag change suggestion.
        :type suggestion_id: UUID
        :type body: ApproveFlagSuggestionRequest
        :rtype: FeatureFlagSuggestionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["suggestion_id"] = suggestion_id

        kwargs["body"] = body

        return self._approve_flag_suggestion_endpoint.call_with_http_info(**kwargs)

    def archive_feature_flag(
        self,
        feature_flag_id: UUID,
        *,
        creation_source: Union[FeatureFlagCreationSource, UnsetType] = unset,
    ) -> FeatureFlagResponse:
        """Archive a feature flag.

        Archives a feature flag. Archived flags are hidden from the main list but remain accessible
        and can be unarchived.

        When backend approvals are enabled and this change requires approval, callers without
        the Feature Flag Approvals Override permission receive ``201 Created`` with a persisted
        suggestion. The change is not applied until the suggestion is approved and applied.
        Use the returned suggestion ID with ``GetFlagSuggestion`` , ``ApproveFlagSuggestion`` ,
        ``RejectFlagSuggestion`` , or ``DeleteFlagSuggestion``.

        While backend approvals are enabled, a conflicting suggestion that is pending, or approved but
        not yet applied, returns ``409 Conflict`` without applying the change, including for callers with
        override permission or when approval is no longer required.

        If backend approvals are enabled and the flag requires approval, a Terraform-attributed archive
        returns 403 instead of creating a suggestion, unless the caller has the Feature Flag Approvals
        Override permission.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :param creation_source: Caller-reported history attribution. When omitted, requests whose User-Agent starts with
            ``terraform-provider-datadog/`` are attributed to ``TF``. Other requests with no explicit source
            have no source recorded. A flag created, updated, or archived with ``TF`` attribution is marked
            as managed by Terraform. Values are case-sensitive.
            Empty, unrecognized, or repeated values return a 400 Bad Request response.
        :type creation_source: FeatureFlagCreationSource, optional
        :rtype: FeatureFlagResponse
        """
        kwargs: Dict[str, Any] = {}
        if creation_source is not unset:
            kwargs["creation_source"] = creation_source

        kwargs["feature_flag_id"] = feature_flag_id

        return self._archive_feature_flag_endpoint.call_with_http_info(**kwargs)

    def archive_saved_filter(
        self,
        saved_filter_id: UUID,
    ) -> None:
        """Archive a saved filter.

        Archives a saved filter. Archived saved filters are hidden from the default saved-filter list and cannot be newly referenced by feature flags.
        Feature flags that already reference the filter continue to evaluate it. Archived saved filters remain retrievable by ID.

        Archiving an already archived saved filter succeeds without changing its original archive timestamp.
        Saved filters that are deleted or belong to another organization return a not found error.
        No request body is required. A successful request returns no response body.

        :param saved_filter_id: The ID of the saved filter to archive.
        :type saved_filter_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["saved_filter_id"] = saved_filter_id

        return self._archive_saved_filter_endpoint.call_with_http_info(**kwargs)

    def create_allocations_for_feature_flag_in_environment(
        self,
        feature_flag_id: UUID,
        environment_id: UUID,
        body: CreateAllocationsRequest,
    ) -> AllocationResponse:
        """Create targeting rules for a flag env.

        Creates a new targeting rule (allocation) for a feature flag in an environment.

        When backend approvals are enabled and this change requires approval, callers without
        the Feature Flag Approvals Override permission receive ``202 Accepted`` with an
        ``approval-required`` resource. No allocation is created and no suggestion is persisted.
        The resource ID is the flag ID. Submit its ``property`` , ``action`` , ``suggestion`` , and ``environment_id``
        to ``CreateFlagSuggestion`` , together with ``notification_rule_targets`` , to request approval.
        The suggestion value contains the complete desired allocation set, including the new rule.

        While backend approvals are enabled, a conflicting suggestion that is pending, or approved but
        not yet applied, returns ``409 Conflict`` , including for callers with override permission or when
        approval is no longer required.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :param environment_id: The ID of the environment.
        :type environment_id: UUID
        :type body: CreateAllocationsRequest
        :rtype: AllocationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["feature_flag_id"] = feature_flag_id

        kwargs["environment_id"] = environment_id

        kwargs["body"] = body

        return self._create_allocations_for_feature_flag_in_environment_endpoint.call_with_http_info(**kwargs)

    def create_feature_flag(
        self,
        body: CreateFeatureFlagRequest,
        *,
        creation_source: Union[FeatureFlagCreationSource, UnsetType] = unset,
    ) -> FeatureFlagResponse:
        """Create a feature flag.

        Creates a new feature flag with variants.

        :type body: CreateFeatureFlagRequest
        :param creation_source: Caller-reported history attribution. When omitted, requests whose User-Agent starts with
            ``terraform-provider-datadog/`` are attributed to ``TF``. Other requests with no explicit source
            have no source recorded. A flag created, updated, or archived with ``TF`` attribution is marked
            as managed by Terraform. Values are case-sensitive.
            Empty, unrecognized, or repeated values return a 400 Bad Request response.
        :type creation_source: FeatureFlagCreationSource, optional
        :rtype: FeatureFlagResponse
        """
        kwargs: Dict[str, Any] = {}
        if creation_source is not unset:
            kwargs["creation_source"] = creation_source

        kwargs["body"] = body

        return self._create_feature_flag_endpoint.call_with_http_info(**kwargs)

    def create_feature_flags_environment(
        self,
        body: CreateEnvironmentRequest,
    ) -> EnvironmentResponse:
        """Create an environment.

        Creates an environment for organizing feature flags. A non-null subject authorization provider ID
        must be registered in the current organization and site, even when authorization is disabled. An unknown
        ID returns ``400 Bad Request`` ; an unavailable registry returns ``503 Service Unavailable``.

        :type body: CreateEnvironmentRequest
        :rtype: EnvironmentResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_feature_flags_environment_endpoint.call_with_http_info(**kwargs)

    def create_flag_suggestion(
        self,
        feature_flag_id: UUID,
        body: CreateFlagSuggestionRequest,
    ) -> FeatureFlagSuggestionResponse:
        """Create a flag change suggestion.

        Creates a persisted suggestion for a feature flag change that requires approval.
        The change is not applied until the suggestion is approved and applied. Requires
        contributor or editor access to the flag. The request must contain at least one
        ``notification_rule_targets`` handle for review notifications.

        Use this endpoint to submit the proposed change from the ``202 Accepted`` approval-required
        response of ``CreateAllocationsForFeatureFlagInEnvironment``. Other approval-gated mutation endpoints
        return ``201 Created`` with a persisted suggestion. Do not submit those suggestions again.

        An ``environment_id`` is required for ``ALLOCATIONS`` , ``DEFAULT_VARIANT`` , and ``OVERRIDE_VARIANT``.
        For allocation and variant changes, ``suggestion`` is a JSON-encoded string, not a nested
        JSON object. Conflicting suggestions that are pending, or approved but not yet applied,
        return ``409 Conflict``.

        The allocations in an ``ALLOCATIONS`` suggestion are validated with the rules that
        ``UpdateAllocationsForFeatureFlagInEnvironment`` applies to a change that requires approval, including the
        rules for request fields, targeting rules and their ``ONE_OF`` and ``NOT_ONE_OF`` value limits, variant and
        metric references, draft allocations, and exposure schedules. A schedule with ``apm_retention`` that has not
        started must be started with the exposure schedule start endpoint, not with ``autostart`` or an
        ``absolute_start_time``. That endpoint's Product Analytics Experiments Write permission checks also apply.
        If that endpoint would reject the allocations, this endpoint returns the same error: ``400 Bad Request`` for
        invalid allocations, for example a ``UNIFORM_INTERVALS`` schedule with a ``selection_interval_ms`` of ``0`` ,
        ``403 Forbidden`` when the caller lacks the Experiments Write permission the lineup needs, and
        ``409 Conflict`` for a lineup that changes or omits a draft allocation.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :type body: CreateFlagSuggestionRequest
        :rtype: FeatureFlagSuggestionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["feature_flag_id"] = feature_flag_id

        kwargs["body"] = body

        return self._create_flag_suggestion_endpoint.call_with_http_info(**kwargs)

    def create_saved_filter(
        self,
        body: CreateSavedFilterRequest,
    ) -> SavedFilterResponse:
        """Create a saved filter.

        Creates a saved filter: a reusable set of targeting conditions that many feature flags can reference.
        Datadog generates the saved filter ID; use the ``data.id`` returned in the response to reference the filter
        from dependent operations.
        Supports both ``RULES`` and ``LIST`` filters. Must contain at least one targeting rule.
        Filter names are unique within an organization, so a name that is already in use returns ``409 Conflict``.
        Saved filters cannot reference other saved filters; a condition carrying a saved filter reference returns
        ``400 Bad Request``. A saved filter can be referenced from a feature flag's allocation targeting rules and
        from experiment protocol targeting rules.
        The optional ``migration_metadata`` attribute is returned by this operation and by the list operation, which
        lets a migration tool recognize the filters it has already imported and make a re-run idempotent.

        :type body: CreateSavedFilterRequest
        :rtype: SavedFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_saved_filter_endpoint.call_with_http_info(**kwargs)

    def create_variant_for_feature_flag(
        self,
        feature_flag_id: UUID,
        body: CreateVariantRequest,
        *,
        creation_source: Union[FeatureFlagCreationSource, UnsetType] = unset,
    ) -> VariantResponse:
        """Add a variant to a feature flag.

        Adds a single new variant to an existing feature flag. This endpoint is
        additive-only: it never modifies existing variants. A request whose ``key``
        already exists on the flag is rejected with ``409 Conflict`` ; a ``value``
        whose type does not match the flag's ``value_type`` is rejected with ``400``.
        The server generates the variant UUID and returns it in the response body;
        callers (for example, the flag-migration tool) need this UUID to reference
        the new variant in subsequent allocation syncs.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :type body: CreateVariantRequest
        :param creation_source: Caller-reported history attribution. When omitted, requests whose User-Agent starts with
            ``terraform-provider-datadog/`` are attributed to ``TF``. Other requests with no explicit source
            have no source recorded. A flag created, updated, or archived with ``TF`` attribution is marked
            as managed by Terraform. Values are case-sensitive.
            Empty, unrecognized, or repeated values return a 400 Bad Request response.
        :type creation_source: FeatureFlagCreationSource, optional
        :rtype: VariantResponse
        """
        kwargs: Dict[str, Any] = {}
        if creation_source is not unset:
            kwargs["creation_source"] = creation_source

        kwargs["feature_flag_id"] = feature_flag_id

        kwargs["body"] = body

        return self._create_variant_for_feature_flag_endpoint.call_with_http_info(**kwargs)

    def delete_feature_flags_environment(
        self,
        environment_id: UUID,
    ) -> None:
        """Delete an environment.

        Deletes an environment. This operation cannot be undone.

        :param environment_id: The ID of the environment.
        :type environment_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["environment_id"] = environment_id

        return self._delete_feature_flags_environment_endpoint.call_with_http_info(**kwargs)

    def delete_flag_suggestion(
        self,
        suggestion_id: UUID,
    ) -> None:
        """Delete or discard a flag change suggestion.

        Deletes a pending suggestion or discards an approved suggestion that has not been
        applied. Requires editor access to the flag, or contributor access for the suggestion's
        creator. Applied and rejected suggestions return ``409 Conflict``. A missing or already
        discarded suggestion returns ``204 No Content``.

        :param suggestion_id: The ID of the feature flag change suggestion.
        :type suggestion_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["suggestion_id"] = suggestion_id

        return self._delete_flag_suggestion_endpoint.call_with_http_info(**kwargs)

    def delete_variant_from_feature_flag(
        self,
        feature_flag_id: UUID,
        variant_id: UUID,
        *,
        creation_source: Union[FeatureFlagCreationSource, UnsetType] = unset,
    ) -> None:
        """Delete a variant.

        Deletes a variant from a feature flag.
        When backend approvals are enabled and this change requires approval, callers without the Feature Flag Approvals Override permission receive ``201 Created`` with a persisted suggestion, in the same format as the ``GetFlagSuggestion`` response. The change is not applied until the suggestion is approved and applied. Use the returned suggestion ID with ``GetFlagSuggestion`` , ``ApproveFlagSuggestion`` , ``RejectFlagSuggestion`` , or ``DeleteFlagSuggestion``.
        While backend approvals are enabled, a conflicting suggestion that is pending, or approved but not yet applied, returns ``409 Conflict`` without applying the change, including for callers with override permission or when approval is no longer required.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :param variant_id: The ID of the variant.
        :type variant_id: UUID
        :param creation_source: Caller-reported history attribution. When omitted, requests whose User-Agent starts with
            ``terraform-provider-datadog/`` are attributed to ``TF``. Other requests with no explicit source
            have no source recorded. A flag created, updated, or archived with ``TF`` attribution is marked
            as managed by Terraform. Values are case-sensitive.
            Empty, unrecognized, or repeated values return a 400 Bad Request response.
        :type creation_source: FeatureFlagCreationSource, optional
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        if creation_source is not unset:
            kwargs["creation_source"] = creation_source

        kwargs["feature_flag_id"] = feature_flag_id

        kwargs["variant_id"] = variant_id

        return self._delete_variant_from_feature_flag_endpoint.call_with_http_info(**kwargs)

    def disable_feature_flag_environment(
        self,
        feature_flag_id: UUID,
        environment_id: UUID,
    ) -> None:
        """Disable a feature flag in an environment.

        Disables a feature flag in a specific environment.

        When backend approvals are enabled and this change requires approval, callers without
        the Feature Flag Approvals Override permission receive ``201 Created`` with a persisted
        suggestion, in the same format as the ``GetFlagSuggestion`` response. The change is not
        applied until the suggestion is approved and applied.
        Use the returned suggestion ID with ``GetFlagSuggestion`` , ``ApproveFlagSuggestion`` ,
        ``RejectFlagSuggestion`` , or ``DeleteFlagSuggestion``.

        While backend approvals are enabled, a conflicting suggestion that is pending, or approved but
        not yet applied, returns ``409 Conflict`` without applying the change, including for callers with
        override permission or when approval is no longer required.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :param environment_id: The ID of the environment.
        :type environment_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["feature_flag_id"] = feature_flag_id

        kwargs["environment_id"] = environment_id

        return self._disable_feature_flag_environment_endpoint.call_with_http_info(**kwargs)

    def enable_feature_flag_environment(
        self,
        feature_flag_id: UUID,
        environment_id: UUID,
    ) -> None:
        """Enable a feature flag in an environment.

        Enables a feature flag in a specific environment.

        When backend approvals are enabled and this change requires approval, callers without
        the Feature Flag Approvals Override permission receive ``201 Created`` with a persisted
        suggestion, in the same format as the ``GetFlagSuggestion`` response. The change is not
        applied until the suggestion is approved and applied.
        Use the returned suggestion ID with ``GetFlagSuggestion`` , ``ApproveFlagSuggestion`` ,
        ``RejectFlagSuggestion`` , or ``DeleteFlagSuggestion``.

        While backend approvals are enabled, a conflicting suggestion that is pending, or approved but
        not yet applied, returns ``409 Conflict`` without applying the change, including for callers with
        override permission or when approval is no longer required.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :param environment_id: The ID of the environment.
        :type environment_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["feature_flag_id"] = feature_flag_id

        kwargs["environment_id"] = environment_id

        return self._enable_feature_flag_environment_endpoint.call_with_http_info(**kwargs)

    def export_feature_flag_history(
        self,
        *,
        start_date: Union[datetime, UnsetType] = unset,
        end_date: Union[datetime, UnsetType] = unset,
        teams: Union[List[str], UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        feature_flag_id: Union[UUID, UnsetType] = unset,
        environment_id: Union[UUID, UnsetType] = unset,
        include_suggestion_events: Union[bool, UnsetType] = unset,
    ) -> str:
        """Export feature flag change history.

        Exports the organization's feature flag change events as a CSV file, newest first, without pagination.
        It accepts the same filters as the List feature flag change history endpoint, and its columns match the CSV export on the flag history page:
        Flag Version, Flag Name, Flag Key, Flag UUID, Action, User Name, User Email, User Type, Environment, and Timestamp.

        If an export fails before the file starts, the response is a JSON:API error. Large exports stream as they are read.
        If an export fails after streaming starts, the connection closes before the file ends, so the download fails instead of
        returning a file with missing rows. An export must finish within the 60-second request timeout. If an export times out,
        narrow the date range.

        :param start_date: Only include changes made after this time, for example ``2026-01-01T00:00:00Z``. The bound is exclusive, so a change made exactly at this time is not included. Omit for no lower bound.
        :type start_date: datetime, optional
        :param end_date: Only include changes made before this time, for example ``2026-02-01T00:00:00Z``. The bound is exclusive, so a change made exactly at this time is not included. Omit for no upper bound. Must be after ``start_date`` when both are set.
        :type end_date: datetime, optional
        :param teams: Only include changes to flags that belong to at least one of these teams. Use team handles without the ``team:`` prefix, as repeated parameters, such as ``teams=checkout&teams=payments``. Handles from ``teams`` and ``team:<handle>`` values from ``tags`` are treated as one set. Handles that are empty, have surrounding white space, or include the ``team:`` prefix return a ``400 Bad Request`` error.
        :type teams: [str], optional
        :param tags: Only include changes to flags that have all of these exact tags, as repeated parameters, such as ``tags=env:prod&tags=tier:1``. Values of the form ``team:<handle>`` match any selected team and are combined with ``teams``. Empty values are ignored.
        :type tags: [str], optional
        :param feature_flag_id: Only include changes to this feature flag.
        :type feature_flag_id: UUID, optional
        :param environment_id: Only include changes to this environment. Changes to the flag itself, which have no environment, are always included.
        :type environment_id: UUID, optional
        :param include_suggestion_events: Also include review events for change requests that needed approval: rejected requests and requests still pending review. Applies only to organizations with flag approvals enabled.
        :type include_suggestion_events: bool, optional
        :rtype: str
        """
        kwargs: Dict[str, Any] = {}
        if start_date is not unset:
            kwargs["start_date"] = start_date

        if end_date is not unset:
            kwargs["end_date"] = end_date

        if teams is not unset:
            kwargs["teams"] = teams

        if tags is not unset:
            kwargs["tags"] = tags

        if feature_flag_id is not unset:
            kwargs["feature_flag_id"] = feature_flag_id

        if environment_id is not unset:
            kwargs["environment_id"] = environment_id

        if include_suggestion_events is not unset:
            kwargs["include_suggestion_events"] = include_suggestion_events

        return self._export_feature_flag_history_endpoint.call_with_http_info(**kwargs)

    def get_feature_flag(
        self,
        feature_flag_id: UUID,
    ) -> FeatureFlagResponse:
        """Get a feature flag.

        Returns the details of a specific feature flag
        including variants and environment status.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :rtype: FeatureFlagResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["feature_flag_id"] = feature_flag_id

        return self._get_feature_flag_endpoint.call_with_http_info(**kwargs)

    def get_feature_flags_environment(
        self,
        environment_id: UUID,
    ) -> EnvironmentResponse:
        """Get an environment.

        Returns the details of a specific environment.

        :param environment_id: The ID of the environment.
        :type environment_id: UUID
        :rtype: EnvironmentResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["environment_id"] = environment_id

        return self._get_feature_flags_environment_endpoint.call_with_http_info(**kwargs)

    def get_flag_suggestion(
        self,
        suggestion_id: UUID,
    ) -> FeatureFlagSuggestionResponse:
        """Get a flag change suggestion.

        Returns a feature flag change suggestion by ID. Use ``lifecycle_status`` to distinguish
        pending, approved, applied, rejected, and discarded suggestions. An approved suggestion
        has not yet been applied; an applied suggestion has changed the flag.

        :param suggestion_id: The ID of the feature flag change suggestion.
        :type suggestion_id: UUID
        :rtype: FeatureFlagSuggestionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["suggestion_id"] = suggestion_id

        return self._get_flag_suggestion_endpoint.call_with_http_info(**kwargs)

    def get_saved_filter(
        self,
        saved_filter_id: UUID,
    ) -> SavedFilterResponse:
        """Get a saved filter.

        Returns a saved filter by ID, including its full targeting rules, conditions, and values.
        Supports both saved lists and saved rules. Targeting rules are combined with OR,
        and conditions within each rule are combined with AND.
        Returns the stored filter definition rather than evaluating it against users or organizations.
        Archived filters can be retrieved. Filters that are deleted or belong to another organization return a not found error.

        :param saved_filter_id: The ID of the saved filter.
        :type saved_filter_id: UUID
        :rtype: SavedFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["saved_filter_id"] = saved_filter_id

        return self._get_saved_filter_endpoint.call_with_http_info(**kwargs)

    def list_feature_flag_history(
        self,
        *,
        start_date: Union[datetime, UnsetType] = unset,
        end_date: Union[datetime, UnsetType] = unset,
        teams: Union[List[str], UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        feature_flag_id: Union[UUID, UnsetType] = unset,
        environment_id: Union[UUID, UnsetType] = unset,
        include_suggestion_events: Union[bool, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
    ) -> ListFeatureFlagHistoryResponse:
        """List feature flag change history.

        Returns the organization's feature flag change events, newest first.
        Each event includes a readable description of the change.
        All filters are optional, and events must match every filter you set. Without a date range, the whole history is listed.
        Results are paginated with ``page[limit]`` and ``page[offset]`` ; follow ``links.next`` to read further back.

        :param start_date: Only include changes made after this time, for example ``2026-01-01T00:00:00Z``. The bound is exclusive, so a change made exactly at this time is not included. Omit for no lower bound.
        :type start_date: datetime, optional
        :param end_date: Only include changes made before this time, for example ``2026-02-01T00:00:00Z``. The bound is exclusive, so a change made exactly at this time is not included. Omit for no upper bound. Must be after ``start_date`` when both are set.
        :type end_date: datetime, optional
        :param teams: Only include changes to flags that belong to at least one of these teams. Use team handles without the ``team:`` prefix, as repeated parameters, such as ``teams=checkout&teams=payments``. Handles from ``teams`` and ``team:<handle>`` values from ``tags`` are treated as one set. Handles that are empty, have surrounding white space, or include the ``team:`` prefix return a ``400 Bad Request`` error.
        :type teams: [str], optional
        :param tags: Only include changes to flags that have all of these exact tags, as repeated parameters, such as ``tags=env:prod&tags=tier:1``. Values of the form ``team:<handle>`` match any selected team and are combined with ``teams``. Empty values are ignored.
        :type tags: [str], optional
        :param feature_flag_id: Only include changes to this feature flag.
        :type feature_flag_id: UUID, optional
        :param environment_id: Only include changes to this environment. Changes to the flag itself, which have no environment, are always included.
        :type environment_id: UUID, optional
        :param include_suggestion_events: Also include review events for change requests that needed approval: rejected requests and requests still pending review. Applies only to organizations with flag approvals enabled.
        :type include_suggestion_events: bool, optional
        :param page_limit: Maximum number of events to return. Defaults to ``25``. Values above ``50`` return ``50`` events. Non-positive or empty values use the default. A non-integer value returns a ``400 Bad Request`` error.
        :type page_limit: int, optional
        :param page_offset: Number of matching events to skip before returning results. Defaults to ``0``. Negative or empty values are set to ``0``. A non-integer value returns a ``400 Bad Request`` error.
        :type page_offset: int, optional
        :rtype: ListFeatureFlagHistoryResponse
        """
        kwargs: Dict[str, Any] = {}
        if start_date is not unset:
            kwargs["start_date"] = start_date

        if end_date is not unset:
            kwargs["end_date"] = end_date

        if teams is not unset:
            kwargs["teams"] = teams

        if tags is not unset:
            kwargs["tags"] = tags

        if feature_flag_id is not unset:
            kwargs["feature_flag_id"] = feature_flag_id

        if environment_id is not unset:
            kwargs["environment_id"] = environment_id

        if include_suggestion_events is not unset:
            kwargs["include_suggestion_events"] = include_suggestion_events

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        return self._list_feature_flag_history_endpoint.call_with_http_info(**kwargs)

    def list_feature_flags(
        self,
        *,
        key: Union[str, UnsetType] = unset,
        is_archived: Union[bool, UnsetType] = unset,
        limit: Union[int, UnsetType] = unset,
        offset: Union[int, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        teams: Union[List[str], UnsetType] = unset,
        production_status: Union[List[FeatureFlagProductionStatus], UnsetType] = unset,
        distribution_channel: Union[FeatureFlagDistributionChannel, UnsetType] = unset,
        search: Union[str, UnsetType] = unset,
        value_type: Union[List[ValueType], UnsetType] = unset,
        created_by: Union[List[UUID], UnsetType] = unset,
        flag_ids: Union[List[UUID], UnsetType] = unset,
        staleness_status: Union[FeatureFlagStalenessStatus, UnsetType] = unset,
        saved_filter_id: Union[UUID, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
    ) -> ListFeatureFlagsResponse:
        """List feature flags.

        Returns a paginated list of feature flags for the organization.
        Supports filtering by key, tags, teams, SDK availability, production status, and other flag properties.
        Use ``page[limit]`` and ``page[offset]`` to paginate, or follow the ``next`` link in the response.

        :param key: Filter feature flags by an exact, case-sensitive key. Use ``search`` for partial matching.
        :type key: str, optional
        :param is_archived: Filter by archived status. If ``true`` , return only archived flags. If ``false`` , return only flags that are not archived. If omitted, return both.
        :type is_archived: bool, optional
        :param limit: Deprecated alias for ``page[limit]``. Use ``page[limit]`` for new requests. Used only when ``page[limit]`` is absent. When both parameters are omitted, the server defaults to ``25``. Values that exceed ``50`` are set to ``50`` ; non-positive or empty values use the server default.
        :type limit: int, optional
        :param offset: Deprecated alias for ``page[offset]``. Used only when ``page[offset]`` is absent. Defaults to ``0``. Negative or empty values are set to ``0``.
        :type offset: int, optional
        :param tags: Filter by exact tag values using repeated parameters, such as ``tags=env:prod&tags=purpose:sitemap``. A flag must have all ordinary tags. Values of the form ``team:<handle>`` match any selected team and are combined with ``teams`` into one set. The result must match all ordinary tags, any selected team, and all other filters. Empty values are ignored.
        :type tags: [str], optional
        :param teams: Filter by team handles without the ``team:`` prefix. Use repeated parameters to filter by multiple team handles, such as ``teams=checkout&teams=payments``. A flag must belong to at least one selected team. Team handles from ``teams`` and ``team:<handle>`` values from tags are treated as a single set and combined with ordinary tags and other filters using AND logic. Duplicate handles do not duplicate results. Unknown handles do not match any flags. Empty handles, surrounding white space, or using the ``team:`` prefix return a bad request error. Response tags are unchanged.
        :type teams: [str], optional
        :param production_status: Filter by status across production environments. Use repeated parameters to match any selected status. ``ENABLED`` matches at least one enabled production environment without a variant override. ``OVERRIDDEN`` matches at least one enabled production environment with a variant override. ``DISABLED`` matches flags whose associated production environments are all disabled. A flag can match both ``ENABLED`` and ``OVERRIDDEN`` in different environments. Flags without associated production environments do not match. This does not filter by a specific environment. Unknown values do not match any status.
        :type production_status: [FeatureFlagProductionStatus], optional
        :param distribution_channel: Filter by SDK availability. ``CLIENT`` returns flags with channel ``CLIENT`` or ``ALL``. ``SERVER`` returns flags with channel ``SERVER`` or ``ALL``. ``ALL`` , an empty value, or omission applies no channel restriction; it does not select only flags whose channel is ``ALL``. Values are case-insensitive and surrounding white space is ignored. Invalid values return a bad request error.
        :type distribution_channel: FeatureFlagDistributionChannel, optional
        :param search: Case-insensitive substring search on flag names, keys, and tag names. Combined with all other filters. An empty value applies no search restriction.
        :type search: str, optional
        :param value_type: Filter by variant value types using repeated parameters. A flag must match at least one selected type. Empty values are ignored. Invalid types return a bad request error.
        :type value_type: [ValueType], optional
        :param created_by: Filter by creator UUIDs using repeated parameters. A flag must match at least one creator. Empty values are ignored. Invalid UUIDs return a bad request error.
        :type created_by: [UUID], optional
        :param flag_ids: Filter by feature flag UUIDs using repeated parameters. A flag must match at least one ID and all other filters. Duplicate IDs return each flag once. Unknown IDs and IDs from other organizations do not match any flags. Empty or invalid UUIDs return a bad request error. Pagination still applies.
        :type flag_ids: [UUID], optional
        :param staleness_status: Filter by the computed staleness status: ``ACTIVE`` , ``STALE`` , or ``PERMANENT``. Values are case-insensitive and surrounding white space is ignored. An empty value or omission applies no restriction. Invalid values return a bad request error. Read the computed result from ``staleness_details.staleness_status`` , not the legacy ``staleness_status`` response field.
        :type staleness_status: FeatureFlagStalenessStatus, optional
        :param saved_filter_id: Filter to flags that reference this saved filter in their targeting conditions. An empty value or omission applies no restriction. An invalid UUID returns a bad request error.
        :type saved_filter_id: UUID, optional
        :param sort: Sort by ``name`` , ``updated_at`` , ``created_at`` , or ``evaluations``. Use a comma-separated list for multiple sort fields and prefix a field with ``-`` for descending order. The default is ``updated_at`` descending. When favorites are enabled, the authenticated user's favorite flags take precedence over the selected ordering. Unknown fields return a bad request error.
        :type sort: str, optional
        :param page_limit: Maximum number of flags to return. Defaults to ``25`` and is capped at ``50``. Values that exceed ``50`` are set to ``50``. Non-positive or empty values use the default. A non-integer value returns a bad request error. Takes precedence over ``limit`` when both are present. Pagination applies even when no pagination parameters are supplied.
        :type page_limit: int, optional
        :param page_offset: Number of matching flags to skip before returning results. Defaults to ``0``. Negative or empty values are set to ``0``. A non-integer value returns a bad request error. Takes precedence over ``offset`` when both are present.
        :type page_offset: int, optional
        :rtype: ListFeatureFlagsResponse
        """
        kwargs: Dict[str, Any] = {}
        if key is not unset:
            kwargs["key"] = key

        if is_archived is not unset:
            kwargs["is_archived"] = is_archived

        if limit is not unset:
            kwargs["limit"] = limit

        if offset is not unset:
            kwargs["offset"] = offset

        if tags is not unset:
            kwargs["tags"] = tags

        if teams is not unset:
            kwargs["teams"] = teams

        if production_status is not unset:
            kwargs["production_status"] = production_status

        if distribution_channel is not unset:
            kwargs["distribution_channel"] = distribution_channel

        if search is not unset:
            kwargs["search"] = search

        if value_type is not unset:
            kwargs["value_type"] = value_type

        if created_by is not unset:
            kwargs["created_by"] = created_by

        if flag_ids is not unset:
            kwargs["flag_ids"] = flag_ids

        if staleness_status is not unset:
            kwargs["staleness_status"] = staleness_status

        if saved_filter_id is not unset:
            kwargs["saved_filter_id"] = saved_filter_id

        if sort is not unset:
            kwargs["sort"] = sort

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        return self._list_feature_flags_endpoint.call_with_http_info(**kwargs)

    def list_feature_flags_environments(
        self,
        *,
        name: Union[str, UnsetType] = unset,
        key: Union[str, UnsetType] = unset,
        dd_env: Union[str, UnsetType] = unset,
        limit: Union[int, UnsetType] = unset,
        offset: Union[int, UnsetType] = unset,
    ) -> ListEnvironmentsResponse:
        """List environments.

        Returns a list of environments for the organization.
        Use ``dd_env`` to filter by an exact DD_ENV value in an environment's ``queries`` list.

        :param name: This parameter is currently ignored. Use dd_env to filter environments.
        :type name: str, optional
        :param key: This parameter is currently ignored. Use dd_env to filter environments.
        :type key: str, optional
        :param dd_env: Filter environments whose queries list contains an exact match for the provided DD_ENV value.
        :type dd_env: str, optional
        :param limit: This parameter is currently ignored. All matching environments are returned.
        :type limit: int, optional
        :param offset: This parameter is currently ignored. All matching environments are returned.
        :type offset: int, optional
        :rtype: ListEnvironmentsResponse
        """
        kwargs: Dict[str, Any] = {}
        if name is not unset:
            kwargs["name"] = name

        if key is not unset:
            kwargs["key"] = key

        if dd_env is not unset:
            kwargs["dd_env"] = dd_env

        if limit is not unset:
            kwargs["limit"] = limit

        if offset is not unset:
            kwargs["offset"] = offset

        return self._list_feature_flags_environments_endpoint.call_with_http_info(**kwargs)

    def list_saved_filters(
        self,
        *,
        search: Union[str, UnsetType] = unset,
        offset: Union[int, UnsetType] = unset,
        include_archived: Union[bool, UnsetType] = unset,
        include_rules: Union[bool, UnsetType] = unset,
    ) -> SavedFiltersListResponse:
        """List saved filters.

        Returns a page of saved filters for the organization, each with the number of feature flags that reference it.
        Page size is fixed at 50; paginate by stepping ``offset``. The ``meta.total`` field carries the full count.
        Each item includes ``migration_metadata`` when present, which lets a migration tool match filters against its
        source system without fetching each one individually.

        :param search: Filter saved filters by a case-insensitive substring match on the name.
        :type search: str, optional
        :param offset: The page offset. Must be zero or greater. Page size is fixed at 50.
        :type offset: int, optional
        :param include_archived: If ``true`` , include archived saved filters. Defaults to ``false``.
        :type include_archived: bool, optional
        :param include_rules: If ``true`` , include the full targeting rules and conditions for each saved filter. Defaults to ``false``.
        :type include_rules: bool, optional
        :rtype: SavedFiltersListResponse
        """
        kwargs: Dict[str, Any] = {}
        if search is not unset:
            kwargs["search"] = search

        if offset is not unset:
            kwargs["offset"] = offset

        if include_archived is not unset:
            kwargs["include_archived"] = include_archived

        if include_rules is not unset:
            kwargs["include_rules"] = include_rules

        return self._list_saved_filters_endpoint.call_with_http_info(**kwargs)

    def pause_exposure_schedule(
        self,
        exposure_schedule_id: UUID,
    ) -> AllocationExposureScheduleResponse:
        """Pause a progressive rollout.

        Pauses a progressive rollout while preserving rollout state.

        :param exposure_schedule_id: The ID of the exposure schedule.
        :type exposure_schedule_id: UUID
        :rtype: AllocationExposureScheduleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["exposure_schedule_id"] = exposure_schedule_id

        return self._pause_exposure_schedule_endpoint.call_with_http_info(**kwargs)

    def reject_flag_suggestion(
        self,
        suggestion_id: UUID,
        body: RejectFlagSuggestionRequest,
    ) -> FeatureFlagSuggestionResponse:
        """Reject a flag change suggestion.

        Rejects a pending feature flag change suggestion without applying the change. Requires
        editor access to the flag or the Feature Flag Approvals Override permission. Rejecting
        an already rejected suggestion succeeds. Approved, applied, or discarded suggestions
        return ``409 Conflict``.

        :param suggestion_id: The ID of the feature flag change suggestion.
        :type suggestion_id: UUID
        :type body: RejectFlagSuggestionRequest
        :rtype: FeatureFlagSuggestionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["suggestion_id"] = suggestion_id

        kwargs["body"] = body

        return self._reject_flag_suggestion_endpoint.call_with_http_info(**kwargs)

    def resume_exposure_schedule(
        self,
        exposure_schedule_id: UUID,
    ) -> AllocationExposureScheduleResponse:
        """Resume a progressive rollout.

        Resumes progression for a previously paused progressive rollout.

        :param exposure_schedule_id: The ID of the exposure schedule.
        :type exposure_schedule_id: UUID
        :rtype: AllocationExposureScheduleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["exposure_schedule_id"] = exposure_schedule_id

        return self._resume_exposure_schedule_endpoint.call_with_http_info(**kwargs)

    def start_exposure_schedule(
        self,
        exposure_schedule_id: UUID,
    ) -> AllocationExposureScheduleResponse:
        """Start a progressive rollout.

        Starts a progressive rollout and begins progression.

        :param exposure_schedule_id: The ID of the exposure schedule.
        :type exposure_schedule_id: UUID
        :rtype: AllocationExposureScheduleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["exposure_schedule_id"] = exposure_schedule_id

        return self._start_exposure_schedule_endpoint.call_with_http_info(**kwargs)

    def stop_exposure_schedule(
        self,
        exposure_schedule_id: UUID,
    ) -> AllocationExposureScheduleResponse:
        """Stop a progressive rollout.

        Stops a progressive rollout and marks it as aborted.

        :param exposure_schedule_id: The ID of the exposure schedule.
        :type exposure_schedule_id: UUID
        :rtype: AllocationExposureScheduleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["exposure_schedule_id"] = exposure_schedule_id

        return self._stop_exposure_schedule_endpoint.call_with_http_info(**kwargs)

    def unarchive_feature_flag(
        self,
        feature_flag_id: UUID,
        *,
        creation_source: Union[FeatureFlagCreationSource, UnsetType] = unset,
    ) -> FeatureFlagResponse:
        """Unarchive a feature flag.

        Unarchives a previously archived feature flag, making it visible in the main list again.

        When backend approvals are enabled and this change requires approval, callers without
        the Feature Flag Approvals Override permission receive ``201 Created`` with a persisted
        suggestion. The change is not applied until the suggestion is approved and applied.
        Use the returned suggestion ID with ``GetFlagSuggestion`` , ``ApproveFlagSuggestion`` ,
        ``RejectFlagSuggestion`` , or ``DeleteFlagSuggestion``.

        While backend approvals are enabled, a conflicting suggestion that is pending, or approved but
        not yet applied, returns ``409 Conflict`` without applying the change, including for callers with
        override permission or when approval is no longer required.

        If backend approvals are enabled and the flag requires approval, a Terraform-attributed
        unarchive returns 403 instead of creating a suggestion, unless the caller has the Feature Flag
        Approvals Override permission.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :param creation_source: Caller-reported history attribution. When omitted, requests whose User-Agent starts with
            ``terraform-provider-datadog/`` are attributed to ``TF``. Other requests with no explicit source
            have no source recorded. A flag created, updated, or archived with ``TF`` attribution is marked
            as managed by Terraform. Values are case-sensitive.
            Empty, unrecognized, or repeated values return a 400 Bad Request response.
        :type creation_source: FeatureFlagCreationSource, optional
        :rtype: FeatureFlagResponse
        """
        kwargs: Dict[str, Any] = {}
        if creation_source is not unset:
            kwargs["creation_source"] = creation_source

        kwargs["feature_flag_id"] = feature_flag_id

        return self._unarchive_feature_flag_endpoint.call_with_http_info(**kwargs)

    def update_allocations_for_feature_flag_in_environment(
        self,
        feature_flag_id: UUID,
        environment_id: UUID,
        body: OverwriteAllocationsRequest,
        *,
        default_variant_key: Union[str, UnsetType] = unset,
    ) -> ListAllocationsResponse:
        """Update targeting rules for a flag.

        Updates targeting rules (allocations) for a feature flag in an environment. This operation
        replaces the existing allocation set with the request payload.

        When backend approvals are enabled and this change requires approval, callers without
        the Feature Flag Approvals Override permission receive ``201 Created`` with a persisted
        suggestion. The change is not applied until the suggestion is approved and applied.
        Use the returned suggestion ID with ``GetFlagSuggestion`` , ``ApproveFlagSuggestion`` ,
        ``RejectFlagSuggestion`` , or ``DeleteFlagSuggestion``.

        While backend approvals are enabled, a conflicting suggestion that is pending, or approved but
        not yet applied, returns ``409 Conflict`` without applying the change, including for callers with
        override permission or when approval is no longer required.

        When approval is required, combining allocation replacement with ``default_variant_key``
        returns ``400 Bad Request``. Omit that parameter and submit the default variant change
        separately with ``CreateFlagSuggestion`` using the ``DEFAULT_VARIANT`` property and the variant ID.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :param environment_id: The ID of the environment.
        :type environment_id: UUID
        :type body: OverwriteAllocationsRequest
        :param default_variant_key: The key of the default variant to set. When approval is required, omit this parameter
            and submit a ``DEFAULT_VARIANT`` suggestion separately.
        :type default_variant_key: str, optional
        :rtype: ListAllocationsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["feature_flag_id"] = feature_flag_id

        kwargs["environment_id"] = environment_id

        if default_variant_key is not unset:
            kwargs["default_variant_key"] = default_variant_key

        kwargs["body"] = body

        return self._update_allocations_for_feature_flag_in_environment_endpoint.call_with_http_info(**kwargs)

    def update_feature_flag(
        self,
        feature_flag_id: UUID,
        body: UpdateFeatureFlagRequest,
        *,
        creation_source: Union[FeatureFlagCreationSource, UnsetType] = unset,
    ) -> FeatureFlagResponse:
        """Update a feature flag.

        Updates an existing feature flag's metadata, including its name,
        description, distribution channel, and tags. Does not modify targeting rules or allocations.

        To change the owning team, update ``tags`` and include a tag of the form
        ``team:<team-handle>`` in the array. ``tags`` is a full replacement of the
        existing tag set (including any ``team:`` tag), so include every tag you
        want to keep, not just the ones you're adding.

        To change the lifecycle, set ``staleness_status`` to ``ACTIVE`` (temporary) or ``PERMANENT``.
        Either value clears any snooze; omit it to keep the lifecycle. Send ``staleness_status`` in a
        separate request from ``distribution_channel`` or ``variants``. Do not copy the top-level
        ``staleness_status`` from a response into the request: that legacy response field is always
        ``ACTIVE`` , so copying it makes a ``PERMANENT`` flag temporary.

        When backend approvals are enabled and a distribution channel change in a request without
        ``variants`` requires approval, callers without the Feature Flag Approvals Override permission
        receive ``201 Created`` with a suggestion instead of an updated flag. No fields in the request
        are applied. The suggestion contains only the distribution channel change. To update other
        fields, such as name, description, JSON schema, and tags, send a separate request without
        ``distribution_channel``.

        While backend approvals are enabled, a request that includes ``distribution_channel`` and not
        ``variants`` returns ``409 Conflict`` if a distribution channel suggestion for the flag is pending,
        or approved but not yet applied. No fields are applied, including for callers with override
        permission.

        When backend approvals are enabled and the flag requires approval, a Terraform-attributed
        update requires the Feature Flag Approvals Override permission, even for a metadata-only edit.
        Without that permission the request returns 403 and creates no suggestion.

        Include ``variants`` to replace the flag's variants in the same transaction as the other changes.
        While backend approvals are enabled, if the flag requires approval and a request with ``variants``
        edits or deletes existing variants or changes ``distribution_channel`` , the request returns 403
        unless the caller has the Feature Flag Approvals Override permission. A 403 response creates no
        suggestion. Otherwise the request returns 409 when a pending suggestion exists for a changed
        ``distribution_channel`` , or when a variant suggestion is pending and the request edits or deletes
        any existing variant. For non-Terraform requests, adding variants needs no approval and does not
        conflict with pending suggestions, the same as creating a single variant.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :type body: UpdateFeatureFlagRequest
        :param creation_source: Caller-reported history attribution. When omitted, requests whose User-Agent starts with
            ``terraform-provider-datadog/`` are attributed to ``TF``. Other requests with no explicit source
            have no source recorded. A flag created, updated, or archived with ``TF`` attribution is marked
            as managed by Terraform. Values are case-sensitive.
            Empty, unrecognized, or repeated values return a 400 Bad Request response.
        :type creation_source: FeatureFlagCreationSource, optional
        :rtype: FeatureFlagResponse
        """
        kwargs: Dict[str, Any] = {}
        if creation_source is not unset:
            kwargs["creation_source"] = creation_source

        kwargs["feature_flag_id"] = feature_flag_id

        kwargs["body"] = body

        return self._update_feature_flag_endpoint.call_with_http_info(**kwargs)

    def update_feature_flag_approvals(
        self,
        feature_flag_id: UUID,
        body: UpdateFeatureFlagApprovalsRequest,
    ) -> FeatureFlagResponse:
        """Set the approval requirement for a feature flag.

        Enables or disables the approval requirement for a feature flag. Requires the Feature
        Flag Write permission and contributor or editor access to the flag. Disabling approvals
        also requires the Feature Flag Approvals Override permission, even if approvals are already disabled.
        This operation updates the setting directly and does not create a suggestion. Changing the setting
        returns ``409 Conflict`` when a pending experiment request or a running approved experiment uses the flag.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :type body: UpdateFeatureFlagApprovalsRequest
        :rtype: FeatureFlagResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["feature_flag_id"] = feature_flag_id

        kwargs["body"] = body

        return self._update_feature_flag_approvals_endpoint.call_with_http_info(**kwargs)

    def update_feature_flags_environment(
        self,
        environment_id: UUID,
        body: UpdateEnvironmentRequest,
    ) -> EnvironmentResponse:
        """Update an environment.

        Updates an environment's name, DD_ENV values, and settings.

        Every request must include ``name`` and ``queries`` , even when changing only subject authorization or evaluation data settings.
        To preserve the current name and DD_ENV values, get the environment first and include those values in the request.

        Omitting ``is_production`` or ``require_feature_flag_approval`` resets that setting to ``false``.
        Include their current values to preserve them. Omitting ``observe_full_evaluation_data`` preserves its current value. Omitting either subject authorization field preserves its stored value. Set ``subject_authorization_oidc_provider_id`` to ``null`` to clear the association while subject authorization is disabled. The following requests return ``400 Bad Request`` : enabling subject authorization without a provider, an unrecognized ``subject_authorization_state`` value, a malformed or zero UUID provider ID, or an unregistered provider ID. If the provider registry is unavailable, a new provider ID returns ``503 Service Unavailable``. Omitted, cleared, or unchanged provider IDs skip the registry check, including when enabling a retained provider. Saving does not verify provider eligibility or key publication, so a successful save does not mean the environment is ready for assignment requests. Concurrent policy changes return ``409 Conflict`` ; reload the environment and retry.

        :param environment_id: The ID of the environment.
        :type environment_id: UUID
        :type body: UpdateEnvironmentRequest
        :rtype: EnvironmentResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["environment_id"] = environment_id

        kwargs["body"] = body

        return self._update_feature_flags_environment_endpoint.call_with_http_info(**kwargs)

    def update_saved_filter_attributes(
        self,
        saved_filter_id: UUID,
        body: PatchSavedFilterRequest,
    ) -> SavedFilterResponse:
        """Patch a saved filter.

        Partially updates a saved filter. Supports both ``LIST`` and ``RULES`` filters.
        Supply at least one of ``name`` , ``description`` , or ``targeting_rules``. Omitted or null fields
        are preserved. Supplying ``targeting_rules`` replaces the entire collection and propagates
        changes to every feature flag that references the saved filter.
        Metadata-only updates do not require edit permission or approval on those feature flags.
        Rule updates require edit permission on all consumer flags and are rejected when approval
        is required, unless the caller has the ``feature_flag_approvals_override`` permission.
        The optional ``last_updated_at`` field detects stale updates. It does not set the update time.

        :param saved_filter_id: The ID of the saved filter.
        :type saved_filter_id: UUID
        :type body: PatchSavedFilterRequest
        :rtype: SavedFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["saved_filter_id"] = saved_filter_id

        kwargs["body"] = body

        return self._update_saved_filter_attributes_endpoint.call_with_http_info(**kwargs)

    def update_variant_for_feature_flag(
        self,
        feature_flag_id: UUID,
        variant_id: UUID,
        body: UpdateVariantRequest,
        *,
        creation_source: Union[FeatureFlagCreationSource, UnsetType] = unset,
    ) -> None:
        """Update a variant.

        Updates the name and value of an existing variant on a feature flag.
        When backend approvals are enabled and this change requires approval, callers without the Feature Flag Approvals Override permission receive ``201 Created`` with a persisted suggestion, in the same format as the ``GetFlagSuggestion`` response. The change is not applied until the suggestion is approved and applied. Use the returned suggestion ID with ``GetFlagSuggestion`` , ``ApproveFlagSuggestion`` , ``RejectFlagSuggestion`` , or ``DeleteFlagSuggestion``.
        While backend approvals are enabled, a conflicting suggestion that is pending, or approved but not yet applied, returns ``409 Conflict`` without applying the change, including for callers with override permission or when approval is no longer required.

        :param feature_flag_id: The ID of the feature flag.
        :type feature_flag_id: UUID
        :param variant_id: The ID of the variant.
        :type variant_id: UUID
        :type body: UpdateVariantRequest
        :param creation_source: Caller-reported history attribution. When omitted, requests whose User-Agent starts with
            ``terraform-provider-datadog/`` are attributed to ``TF``. Other requests with no explicit source
            have no source recorded. A flag created, updated, or archived with ``TF`` attribution is marked
            as managed by Terraform. Values are case-sensitive.
            Empty, unrecognized, or repeated values return a 400 Bad Request response.
        :type creation_source: FeatureFlagCreationSource, optional
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        if creation_source is not unset:
            kwargs["creation_source"] = creation_source

        kwargs["feature_flag_id"] = feature_flag_id

        kwargs["variant_id"] = variant_id

        kwargs["body"] = body

        return self._update_variant_for_feature_flag_endpoint.call_with_http_info(**kwargs)
