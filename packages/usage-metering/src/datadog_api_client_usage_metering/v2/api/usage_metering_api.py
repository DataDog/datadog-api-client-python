# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

import collections
from typing import Any, Dict, Union
import warnings

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_core.model_utils import (
    datetime,
    set_attribute_from_path,
    get_attribute_from_path,
    UnsetType,
    unset,
    UUID,
)
from datadog_api_client_usage_metering.v2.model.active_billing_dimensions_response import (
    ActiveBillingDimensionsResponse,
)
from datadog_api_client_usage_metering.v2.model.monthly_cost_attribution_response import MonthlyCostAttributionResponse
from datadog_api_client_usage_metering.v2.model.sort_direction import SortDirection
from datadog_api_client_usage_metering.v2.model.temporary_grant_request_list_response import (
    TemporaryGrantRequestListResponse,
)
from datadog_api_client_usage_metering.v2.model.temporary_grant_request_status import TemporaryGrantRequestStatus
from datadog_api_client_usage_metering.v2.model.temporary_grant_request_data import TemporaryGrantRequestData
from datadog_api_client_usage_metering.v2.model.temporary_grant_request_response import TemporaryGrantRequestResponse
from datadog_api_client_usage_metering.v2.model.temporary_grant_request_decision_request import (
    TemporaryGrantRequestDecisionRequest,
)
from datadog_api_client_usage_metering.v2.model.usage_application_security_monitoring_response import (
    UsageApplicationSecurityMonitoringResponse,
)
from datadog_api_client_usage_metering.v2.model.billing_dimensions_mapping_response import (
    BillingDimensionsMappingResponse,
)
from datadog_api_client_usage_metering.v2.model.cost_by_org_response import CostByOrgResponse
from datadog_api_client_usage_metering.v2.model.cost_aggregation_type import CostAggregationType
from datadog_api_client_usage_metering.v2.model.hourly_usage_response import HourlyUsageResponse
from datadog_api_client_usage_metering.v2.model.usage_lambda_traced_invocations_response import (
    UsageLambdaTracedInvocationsResponse,
)
from datadog_api_client_usage_metering.v2.model.monthly_resources_response import MonthlyResourcesResponse
from datadog_api_client_usage_metering.v2.model.monthly_resources_view import MonthlyResourcesView
from datadog_api_client_usage_metering.v2.model.usage_observability_pipelines_response import (
    UsageObservabilityPipelinesResponse,
)
from datadog_api_client_usage_metering.v2.model.projected_cost_response import ProjectedCostResponse
from datadog_api_client_usage_metering.v2.model.usage_quotas_list_response import UsageQuotasListResponse
from datadog_api_client_usage_metering.v2.model.usage_quota_response_data import UsageQuotaResponseData
from datadog_api_client_usage_metering.v2.model.usage_quotas_bulk_response import UsageQuotasBulkResponse
from datadog_api_client_usage_metering.v2.model.usage_quotas_create_request import UsageQuotasCreateRequest
from datadog_api_client_usage_metering.v2.model.usage_quota_response import UsageQuotaResponse
from datadog_api_client_usage_metering.v2.model.usage_quota_update_request import UsageQuotaUpdateRequest
from datadog_api_client_usage_metering.v2.model.usage_summary_available_fields_response import (
    UsageSummaryAvailableFieldsResponse,
)
from datadog_api_client_usage_metering.v2.model.temporary_grant_request_create_request import (
    TemporaryGrantRequestCreateRequest,
)
from datadog_api_client_usage_metering.v2.model.usage_attribution_types_response import UsageAttributionTypesResponse
from datadog_api_client_usage_metering.version import __version__

_USER_AGENT = package_user_agent("usage-metering", __version__)


class UsageMeteringApi:
    """
    The usage metering API allows you to get hourly, daily, and
    monthly usage across multiple facets of Datadog.
    This API is available to all Pro and Enterprise customers.

    **Note** : Usage data is delayed by up to 72 hours from when it was incurred.
    It is retained for 15 months.

    You can retrieve up to 24 hours of hourly usage data for multiple organizations,
    and up to two months of hourly usage data for a single organization in one request.
    Learn more on the `usage details documentation <https://docs.datadoghq.com/account_management/billing/usage_details/>`_.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_quotas_endpoint = _Endpoint(
            settings={
                "response_type": (UsageQuotasBulkResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/quotas/{quota_namespace}",
                "operation_id": "create_quotas",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "quota_namespace": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "quota_namespace",
                    "location": "path",
                },
                "include_descendants": {
                    "openapi_types": (bool,),
                    "attribute": "include_descendants",
                    "location": "query",
                },
                "create_only": {
                    "openapi_types": (bool,),
                    "attribute": "create_only",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UsageQuotasCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_temporary_grant_request_endpoint = _Endpoint(
            settings={
                "response_type": (TemporaryGrantRequestResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/temporary-grant-requests",
                "operation_id": "create_temporary_grant_request",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TemporaryGrantRequestCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_pending_quota_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/quotas/{quota_namespace}/{id}/pending",
                "operation_id": "delete_pending_quota",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "include_descendants": {
                    "openapi_types": (bool,),
                    "attribute": "include_descendants",
                    "location": "query",
                },
                "quota_namespace": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "quota_namespace",
                    "location": "path",
                },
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

        self._delete_quota_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/quotas/{quota_namespace}/{id}",
                "operation_id": "delete_quota",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "include_descendants": {
                    "openapi_types": (bool,),
                    "attribute": "include_descendants",
                    "location": "query",
                },
                "quota_namespace": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "quota_namespace",
                    "location": "path",
                },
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

        self._delete_requested_temporary_grant_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/admin/temporary-grant-requests/{request_id}/grant",
                "operation_id": "delete_requested_temporary_grant",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "request_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "request_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_temporary_grant_request_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/temporary-grant-requests/{request_id}",
                "operation_id": "delete_temporary_grant_request",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "request_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "request_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_active_billing_dimensions_endpoint = _Endpoint(
            settings={
                "response_type": (ActiveBillingDimensionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost_by_tag/active_billing_dimensions",
                "operation_id": "get_active_billing_dimensions",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_billing_dimension_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (BillingDimensionsMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/billing_dimension_mapping",
                "operation_id": "get_billing_dimension_mapping",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_month": {
                    "openapi_types": (datetime,),
                    "attribute": "filter[month]",
                    "location": "query",
                },
                "filter_view": {
                    "openapi_types": (str,),
                    "attribute": "filter[view]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_cost_by_org_endpoint = _Endpoint(
            settings={
                "response_type": (CostByOrgResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/cost_by_org",
                "operation_id": "get_cost_by_org",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "start_month": {
                    "required": True,
                    "openapi_types": (datetime,),
                    "attribute": "start_month",
                    "location": "query",
                },
                "end_month": {
                    "openapi_types": (datetime,),
                    "attribute": "end_month",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_estimated_cost_by_org_endpoint = _Endpoint(
            settings={
                "response_type": (CostByOrgResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/estimated_cost",
                "operation_id": "get_estimated_cost_by_org",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "view": {
                    "openapi_types": (str,),
                    "attribute": "view",
                    "location": "query",
                },
                "start_month": {
                    "openapi_types": (datetime,),
                    "attribute": "start_month",
                    "location": "query",
                },
                "end_month": {
                    "openapi_types": (datetime,),
                    "attribute": "end_month",
                    "location": "query",
                },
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
                "cost_aggregation": {
                    "openapi_types": (CostAggregationType,),
                    "attribute": "cost_aggregation",
                    "location": "query",
                },
                "include_connected_accounts": {
                    "openapi_types": (bool,),
                    "attribute": "include_connected_accounts",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_historical_cost_by_org_endpoint = _Endpoint(
            settings={
                "response_type": (CostByOrgResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/historical_cost",
                "operation_id": "get_historical_cost_by_org",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "start_month": {
                    "required": True,
                    "openapi_types": (datetime,),
                    "attribute": "start_month",
                    "location": "query",
                },
                "view": {
                    "openapi_types": (str,),
                    "attribute": "view",
                    "location": "query",
                },
                "end_month": {
                    "openapi_types": (datetime,),
                    "attribute": "end_month",
                    "location": "query",
                },
                "include_connected_accounts": {
                    "openapi_types": (bool,),
                    "attribute": "include_connected_accounts",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_hourly_usage_endpoint = _Endpoint(
            settings={
                "response_type": (HourlyUsageResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/hourly_usage",
                "operation_id": "get_hourly_usage",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_timestamp_start": {
                    "required": True,
                    "openapi_types": (datetime,),
                    "attribute": "filter[timestamp][start]",
                    "location": "query",
                },
                "filter_timestamp_end": {
                    "openapi_types": (datetime,),
                    "attribute": "filter[timestamp][end]",
                    "location": "query",
                },
                "filter_product_families": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "filter[product_families]",
                    "location": "query",
                },
                "filter_include_descendants": {
                    "openapi_types": (bool,),
                    "attribute": "filter[include_descendants]",
                    "location": "query",
                },
                "filter_include_connected_accounts": {
                    "openapi_types": (bool,),
                    "attribute": "filter[include_connected_accounts]",
                    "location": "query",
                },
                "filter_include_breakdown": {
                    "openapi_types": (bool,),
                    "attribute": "filter[include_breakdown]",
                    "location": "query",
                },
                "filter_versions": {
                    "openapi_types": (str,),
                    "attribute": "filter[versions]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 500,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "page_next_record_id": {
                    "openapi_types": (str,),
                    "attribute": "page[next_record_id]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_monthly_cost_attribution_endpoint = _Endpoint(
            settings={
                "response_type": (MonthlyCostAttributionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost_by_tag/monthly_cost_attribution",
                "operation_id": "get_monthly_cost_attribution",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "start_month": {
                    "required": True,
                    "openapi_types": (datetime,),
                    "attribute": "start_month",
                    "location": "query",
                },
                "end_month": {
                    "openapi_types": (datetime,),
                    "attribute": "end_month",
                    "location": "query",
                },
                "fields": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "fields",
                    "location": "query",
                },
                "sort_direction": {
                    "openapi_types": (SortDirection,),
                    "attribute": "sort_direction",
                    "location": "query",
                },
                "sort_name": {
                    "openapi_types": (str,),
                    "attribute": "sort_name",
                    "location": "query",
                },
                "tag_breakdown_keys": {
                    "openapi_types": (str,),
                    "attribute": "tag_breakdown_keys",
                    "location": "query",
                },
                "next_record_id": {
                    "openapi_types": (str,),
                    "attribute": "next_record_id",
                    "location": "query",
                },
                "include_descendants": {
                    "openapi_types": (bool,),
                    "attribute": "include_descendants",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_my_temporary_grant_request_endpoint = _Endpoint(
            settings={
                "response_type": (TemporaryGrantRequestResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/temporary-grant-requests/{request_id}",
                "operation_id": "get_my_temporary_grant_request",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "request_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "request_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_projected_cost_endpoint = _Endpoint(
            settings={
                "response_type": (ProjectedCostResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/projected_cost",
                "operation_id": "get_projected_cost",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "view": {
                    "openapi_types": (str,),
                    "attribute": "view",
                    "location": "query",
                },
                "include_connected_accounts": {
                    "openapi_types": (bool,),
                    "attribute": "include_connected_accounts",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_quota_endpoint = _Endpoint(
            settings={
                "response_type": (UsageQuotaResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/quotas/{quota_namespace}/{id}",
                "operation_id": "get_quota",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "include_descendants": {
                    "openapi_types": (bool,),
                    "attribute": "include_descendants",
                    "location": "query",
                },
                "quota_namespace": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "quota_namespace",
                    "location": "path",
                },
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

        self._get_temporary_grant_request_endpoint = _Endpoint(
            settings={
                "response_type": (TemporaryGrantRequestResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/admin/temporary-grant-requests/{request_id}",
                "operation_id": "get_temporary_grant_request",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "request_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "request_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_usage_application_security_monitoring_endpoint = _Endpoint(
            settings={
                "response_type": (UsageApplicationSecurityMonitoringResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/application_security",
                "operation_id": "get_usage_application_security_monitoring",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "start_hr": {
                    "required": True,
                    "openapi_types": (datetime,),
                    "attribute": "start_hr",
                    "location": "query",
                },
                "end_hr": {
                    "openapi_types": (datetime,),
                    "attribute": "end_hr",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_usage_attribution_types_endpoint = _Endpoint(
            settings={
                "response_type": (UsageAttributionTypesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/usage-attribution-types",
                "operation_id": "get_usage_attribution_types",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_usage_lambda_traced_invocations_endpoint = _Endpoint(
            settings={
                "response_type": (UsageLambdaTracedInvocationsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/lambda_traced_invocations",
                "operation_id": "get_usage_lambda_traced_invocations",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "start_hr": {
                    "required": True,
                    "openapi_types": (datetime,),
                    "attribute": "start_hr",
                    "location": "query",
                },
                "end_hr": {
                    "openapi_types": (datetime,),
                    "attribute": "end_hr",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_usage_monthly_resources_endpoint = _Endpoint(
            settings={
                "response_type": (MonthlyResourcesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/monthly_resources",
                "operation_id": "get_usage_monthly_resources",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_billing_dimension": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "filter[billing_dimension]",
                    "location": "query",
                },
                "filter_month": {
                    "required": True,
                    "validation": {},
                    "openapi_types": (str,),
                    "attribute": "filter[month]",
                    "location": "query",
                },
                "filter_view": {
                    "required": True,
                    "openapi_types": (MonthlyResourcesView,),
                    "attribute": "filter[view]",
                    "location": "query",
                },
                "filter_include_descendants": {
                    "openapi_types": (bool,),
                    "attribute": "filter[include_descendants]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 100000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "page_next_record_id": {
                    "openapi_types": (str,),
                    "attribute": "page[next_record_id]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_usage_observability_pipelines_endpoint = _Endpoint(
            settings={
                "response_type": (UsageObservabilityPipelinesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/observability_pipelines",
                "operation_id": "get_usage_observability_pipelines",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "start_hr": {
                    "required": True,
                    "openapi_types": (datetime,),
                    "attribute": "start_hr",
                    "location": "query",
                },
                "end_hr": {
                    "openapi_types": (datetime,),
                    "attribute": "end_hr",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._get_usage_summary_available_fields_endpoint = _Endpoint(
            settings={
                "response_type": (UsageSummaryAvailableFieldsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/summary/available_fields",
                "operation_id": "get_usage_summary_available_fields",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json;datetime-format=rfc3339"],
            },
            api_client=api_client,
        )

        self._list_my_temporary_grant_requests_endpoint = _Endpoint(
            settings={
                "response_type": (TemporaryGrantRequestListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/temporary-grant-requests",
                "operation_id": "list_my_temporary_grant_requests",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_status": {
                    "openapi_types": (TemporaryGrantRequestStatus,),
                    "attribute": "filter[status]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 100,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "page_cursor": {
                    "openapi_types": (UUID,),
                    "attribute": "page[cursor]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_quotas_endpoint = _Endpoint(
            settings={
                "response_type": (UsageQuotasListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/quotas/{quota_namespace}",
                "operation_id": "list_quotas",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "quota_namespace": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "quota_namespace",
                    "location": "path",
                },
                "include_descendants": {
                    "openapi_types": (bool,),
                    "attribute": "include_descendants",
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
                        "inclusive_minimum": 1,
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

        self._list_temporary_grant_requests_endpoint = _Endpoint(
            settings={
                "response_type": (TemporaryGrantRequestListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/admin/temporary-grant-requests",
                "operation_id": "list_temporary_grant_requests",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_status": {
                    "openapi_types": (TemporaryGrantRequestStatus,),
                    "attribute": "filter[status]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 100,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "page_cursor": {
                    "openapi_types": (UUID,),
                    "attribute": "page[cursor]",
                    "location": "query",
                },
                "filter_requested_by_user_id": {
                    "openapi_types": (UUID,),
                    "attribute": "filter[requested_by_user_id]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._update_quota_endpoint = _Endpoint(
            settings={
                "response_type": (UsageQuotaResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/quotas/{quota_namespace}/{id}",
                "operation_id": "update_quota",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "include_descendants": {
                    "openapi_types": (bool,),
                    "attribute": "include_descendants",
                    "location": "query",
                },
                "quota_namespace": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "quota_namespace",
                    "location": "path",
                },
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UsageQuotaUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_temporary_grant_request_endpoint = _Endpoint(
            settings={
                "response_type": (TemporaryGrantRequestResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/usage/admin/temporary-grant-requests/{request_id}/decision",
                "operation_id": "update_temporary_grant_request",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "request_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "request_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (TemporaryGrantRequestDecisionRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_quotas(
        self,
        quota_namespace: str,
        body: UsageQuotasCreateRequest,
        *,
        include_descendants: Union[bool, UnsetType] = unset,
        create_only: Union[bool, UnsetType] = unset,
    ) -> UsageQuotasBulkResponse:
        """Create or update usage quotas.

        Creates or updates one or more usage quotas by scope. If a quota already exists for a supplied scope, it is updated.
        Otherwise, a quota is created only when ``usage_limit`` and ``enforced`` are provided.
        Set ``create_only=true`` to atomically create exactly one quota in the caller's organization and reject an
        existing quota with ``409`` instead of updating it. This mode does not support pending limits or descendant writes.
        Repeated create-only requests do not replay the original response. If a response is lost, a retry can return ``409``
        even if the first request succeeded; reconcile the outcome before retrying or importing the quota.
        For the organization-wide quota, ``pending_usage_limit`` schedules a limit for the next usage period and can
        accompany an immediate limit or update an existing quota by itself.
        Scheduled changes follow ``include_descendants`` like the other fields. Requires the ``billing_edit`` permission.

        **Quota namespaces and scope keys**

        The ``quota_namespace`` path parameter selects the product whose usage quotas are managed. Each namespace
        supports its own scope keys, described below. Omit ``scope`` for the organization-wide quota.

        **ai_credits scope keys**

        Each item's ``scope`` contains exactly one of the following keys.

        **user_handle**

        * **Value:** One of the following:

          * A user's handle, such as ``jane@example.com``. User handles are returned in the
            ``data[].attributes.handle`` field by the
            `Users API <https://docs.datadoghq.com/api/latest/users/#list-all-users>`_.
          * ``"*"`` , the default quota applied to users without a specific quota.
          * ``"*agents*"`` , the quota shared by all autonomous agents.

        * **Validation:** A specific handle must identify an existing user in the caller's organization when
          ``include_descendants`` is false. When ``include_descendants`` is true, the handle must exist in the caller's
          organization or in at least one targeted descendant organization. The quota is then applied only to the
          organizations where the handle exists, and the item fails only if the handle exists in none of them.

        **role_uuid**

        * **Value:** The UUID of a role, for example ``12345678-1234-1234-1234-123456789012``. ``"*"`` is not accepted
          because there is no default role quota. Role UUIDs are returned in the ``data[].id`` field by the
          `Roles API <https://docs.datadoghq.com/api/latest/roles/#list-roles>`_.
        * **Validation:** The role must exist in the caller's organization. Role UUIDs are unique, so
          ``include_descendants`` has no effect on a ``role_uuid`` scope: the role is validated against the caller's
          organization only.

        **team_id** (private preview)

        * **Value:** The ID of a team. Team IDs are returned in the ``data[].id`` field by the
          `Teams API <https://docs.datadoghq.com/api/latest/teams/get-all-teams/>`_.
        * **Availability:** Quotas on ``team_id`` are in private preview. Contact your Datadog account team to request access.

        :param quota_namespace: The product-specific namespace whose usage quotas are being managed.
        :type quota_namespace: str
        :param body: The usage quotas to create or update.
        :type body: UsageQuotasCreateRequest
        :param include_descendants: Whether to write every item in the request to the caller's organization and all of its descendant organizations, instead of only the caller's organization. Only descendants in the same data center are supported. For a user-handle scope, the quota is applied only to the caller's organization and to descendant organizations where that user handle exists; the item fails only if the handle exists in none of them.
        :type include_descendants: bool, optional
        :param create_only: Create one quota without updating an existing quota. Requires exactly one item that specifies ``usage_limit`` and ``enforced`` , omits ``pending_usage_limit`` , and sets ``include_descendants=false``. The quota belongs to the caller's organization. An existing quota returns ``409`` without being modified.
        :type create_only: bool, optional
        :rtype: UsageQuotasBulkResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["quota_namespace"] = quota_namespace

        if include_descendants is not unset:
            kwargs["include_descendants"] = include_descendants

        if create_only is not unset:
            kwargs["create_only"] = create_only

        kwargs["body"] = body

        return self._create_quotas_endpoint.call_with_http_info(**kwargs)

    def create_temporary_grant_request(
        self,
        body: TemporaryGrantRequestCreateRequest,
    ) -> TemporaryGrantRequestResponse:
        """Create a temporary grant request.

        Request a temporary increase to your monthly AI credit limit. Set ``total`` to the new monthly limit you need, in whole credits, not the number of credits to add. Include a justification and, optionally, an expiry. If you omit the expiry, the grant ends at the next UTC month boundary. A user with the Billing Edit permission approves or denies the request. Requires an authenticated human user. Service-account credentials are unsupported.

        :type body: TemporaryGrantRequestCreateRequest
        :rtype: TemporaryGrantRequestResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_temporary_grant_request_endpoint.call_with_http_info(**kwargs)

    def delete_pending_quota(
        self,
        quota_namespace: str,
        id: str,
        *,
        include_descendants: Union[bool, UnsetType] = unset,
    ) -> None:
        """Cancel a scheduled usage quota limit.

        Cancels the limit change scheduled to take effect at the start of the next usage period, leaving the usage quota and its current limit unchanged. Returns ``404`` when the quota does not exist, has no scheduled change, or its scheduled change has already taken effect; in every case the quota is left unchanged. The quota must belong to the caller's organization or one of its descendants, and its opaque identifier must belong to the requested quota namespace. Requires the ``billing_edit`` permission.

        :param quota_namespace: The product-specific namespace whose usage quotas are being managed.
        :type quota_namespace: str
        :param id: The opaque quota identifier returned by a previous list or create request. Clients must pass this value verbatim.
        :type id: str
        :param include_descendants: Allow access to authorized descendant organizations in the same data center. When false, an identifier belonging to any other organization returns 403. Defaults to true for ID-based operations to preserve existing descendant access.
        :type include_descendants: bool, optional
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        if include_descendants is not unset:
            kwargs["include_descendants"] = include_descendants

        kwargs["quota_namespace"] = quota_namespace

        kwargs["id"] = id

        return self._delete_pending_quota_endpoint.call_with_http_info(**kwargs)

    def delete_quota(
        self,
        quota_namespace: str,
        id: str,
        *,
        include_descendants: Union[bool, UnsetType] = unset,
    ) -> None:
        """Delete a usage quota.

        Deletes a usage quota by its opaque identifier. The quota must belong to the caller's organization or one of its descendants, and its opaque identifier must belong to the requested quota namespace. Requires the ``billing_edit`` permission.

        :param quota_namespace: The product-specific namespace whose usage quotas are being managed.
        :type quota_namespace: str
        :param id: The opaque quota identifier returned by a previous list or create request. Clients must pass this value verbatim.
        :type id: str
        :param include_descendants: Allow access to authorized descendant organizations in the same data center. When false, an identifier belonging to any other organization returns 403. Defaults to true for ID-based operations to preserve existing descendant access.
        :type include_descendants: bool, optional
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        if include_descendants is not unset:
            kwargs["include_descendants"] = include_descendants

        kwargs["quota_namespace"] = quota_namespace

        kwargs["id"] = id

        return self._delete_quota_endpoint.call_with_http_info(**kwargs)

    def delete_requested_temporary_grant(
        self,
        request_id: UUID,
    ) -> None:
        """Revoke a requested temporary grant.

        Revoke only the grant that's still associated with this approved request. The request and audit history remain. A stale request can't revoke a replacement grant. Requires the Billing Edit permission. Requires an authenticated human user. Service-account credentials aren't supported. Request status remains approved after the grant's expiry, revocation, or replacement.

        :param request_id: The temporary grant request UUID.
        :type request_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["request_id"] = request_id

        return self._delete_requested_temporary_grant_endpoint.call_with_http_info(**kwargs)

    def delete_temporary_grant_request(
        self,
        request_id: UUID,
    ) -> None:
        """Cancel your temporary grant request.

        Cancel a pending request that you own. The request history is kept, and no grant is created or revoked. Requires an authenticated human user. Service-account credentials are unsupported.

        :param request_id: The temporary grant request UUID.
        :type request_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["request_id"] = request_id

        return self._delete_temporary_grant_request_endpoint.call_with_http_info(**kwargs)

    def get_active_billing_dimensions(
        self,
    ) -> ActiveBillingDimensionsResponse:
        """Get active billing dimensions for cost attribution.

        Get active billing dimensions for cost attribution. Cost data for a given month becomes available no later than the 19th of the following month.

        :rtype: ActiveBillingDimensionsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_active_billing_dimensions_endpoint.call_with_http_info(**kwargs)

    def get_billing_dimension_mapping(
        self,
        *,
        filter_month: Union[datetime, UnsetType] = unset,
        filter_view: Union[str, UnsetType] = unset,
    ) -> BillingDimensionsMappingResponse:
        """Get billing dimension mapping for usage endpoints.

        Get a mapping of billing dimensions to the corresponding keys for the supported usage metering public API endpoints.
        Mapping data is updated on a monthly cadence.

        This endpoint is only accessible to `parent-level organizations <https://docs.datadoghq.com/account_management/multi_organization/>`_.

        :param filter_month: Datetime in ISO-8601 format, UTC, and for mappings beginning this month. Defaults to the current month.
        :type filter_month: datetime, optional
        :param filter_view: String to specify whether to retrieve active billing dimension mappings for the contract or for all available mappings. Allowed views have the string ``active`` or ``all``. Defaults to ``active``.
        :type filter_view: str, optional
        :rtype: BillingDimensionsMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_month is not unset:
            kwargs["filter_month"] = filter_month

        if filter_view is not unset:
            kwargs["filter_view"] = filter_view

        return self._get_billing_dimension_mapping_endpoint.call_with_http_info(**kwargs)

    def get_cost_by_org(
        self,
        start_month: datetime,
        *,
        end_month: Union[datetime, UnsetType] = unset,
    ) -> CostByOrgResponse:
        """Get cost across multi-org account. **Deprecated**.

        Get cost across multi-org account.
        Cost by org data for a given month becomes available no later than the 16th of the following month.
        **Note:** This endpoint has been deprecated. Please use the new endpoint
        ` ``/historical_cost`` <https://docs.datadoghq.com/api/latest/usage-metering/#get-historical-cost-across-your-account>`_
        instead.

        This endpoint is only accessible for `parent-level organizations <https://docs.datadoghq.com/account_management/multi_organization/>`_.

        :param start_month: Datetime in ISO-8601 format, UTC, precise to month: ``[YYYY-MM]`` for cost beginning this month.
        :type start_month: datetime
        :param end_month: Datetime in ISO-8601 format, UTC, precise to month: ``[YYYY-MM]`` for cost ending this month.
        :type end_month: datetime, optional
        :rtype: CostByOrgResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["start_month"] = start_month

        if end_month is not unset:
            kwargs["end_month"] = end_month

        warnings.warn("get_cost_by_org is deprecated", DeprecationWarning, stacklevel=2)
        return self._get_cost_by_org_endpoint.call_with_http_info(**kwargs)

    def get_estimated_cost_by_org(
        self,
        *,
        view: Union[str, UnsetType] = unset,
        start_month: Union[datetime, UnsetType] = unset,
        end_month: Union[datetime, UnsetType] = unset,
        start_date: Union[datetime, UnsetType] = unset,
        end_date: Union[datetime, UnsetType] = unset,
        cost_aggregation: Union[CostAggregationType, UnsetType] = unset,
        include_connected_accounts: Union[bool, UnsetType] = unset,
    ) -> CostByOrgResponse:
        """Get estimated cost across your account.

        Get estimated cost across multi-org and single root-org accounts.
        Estimated cost data is only available for the current month and previous month
        and is delayed by up to 72 hours from when it was incurred.
        To access historical costs prior to this, use the ``/historical_cost`` endpoint.

        This endpoint is only accessible for `parent-level organizations <https://docs.datadoghq.com/account_management/multi_organization/>`_.

        :param view: String to specify whether cost is broken down at a parent-org level or at the sub-org level. Available views are ``summary`` and ``sub-org``. Defaults to ``summary``.
        :type view: str, optional
        :param start_month: Datetime in ISO-8601 format, UTC, precise to month: ``[YYYY-MM]`` for cost beginning this month. **Either start_month or start_date should be specified, but not both.** (start_month cannot go beyond two months in the past). Provide an ``end_month`` to view month-over-month cost.
        :type start_month: datetime, optional
        :param end_month: Datetime in ISO-8601 format, UTC, precise to month: ``[YYYY-MM]`` for cost ending this month.
        :type end_month: datetime, optional
        :param start_date: Datetime in ISO-8601 format, UTC, precise to day: ``[YYYY-MM-DD]`` for cost beginning this day. **Either start_month or start_date should be specified, but not both.** (start_date cannot go beyond two months in the past). Provide an ``end_date`` to view day-over-day cumulative cost.
        :type start_date: datetime, optional
        :param end_date: Datetime in ISO-8601 format, UTC, precise to day: ``[YYYY-MM-DD]`` for cost ending this day.
        :type end_date: datetime, optional
        :param cost_aggregation: Controls how costs are aggregated when using ``start_date``. The ``cumulative`` option returns month-to-date running totals.
        :type cost_aggregation: CostAggregationType, optional
        :param include_connected_accounts: Boolean to specify whether to include accounts connected to the current account as partner customers in the Datadog partner network program. Defaults to ``false``.
        :type include_connected_accounts: bool, optional
        :rtype: CostByOrgResponse
        """
        kwargs: Dict[str, Any] = {}
        if view is not unset:
            kwargs["view"] = view

        if start_month is not unset:
            kwargs["start_month"] = start_month

        if end_month is not unset:
            kwargs["end_month"] = end_month

        if start_date is not unset:
            kwargs["start_date"] = start_date

        if end_date is not unset:
            kwargs["end_date"] = end_date

        if cost_aggregation is not unset:
            kwargs["cost_aggregation"] = cost_aggregation

        if include_connected_accounts is not unset:
            kwargs["include_connected_accounts"] = include_connected_accounts

        return self._get_estimated_cost_by_org_endpoint.call_with_http_info(**kwargs)

    def get_historical_cost_by_org(
        self,
        start_month: datetime,
        *,
        view: Union[str, UnsetType] = unset,
        end_month: Union[datetime, UnsetType] = unset,
        include_connected_accounts: Union[bool, UnsetType] = unset,
    ) -> CostByOrgResponse:
        """Get historical cost across your account.

        Get historical cost across multi-org and single root-org accounts.
        Cost data for a given month becomes available no later than the 16th of the following month.

        This endpoint is only accessible for `parent-level organizations <https://docs.datadoghq.com/account_management/multi_organization/>`_.

        :param start_month: Datetime in ISO-8601 format, UTC, precise to month: ``[YYYY-MM]`` for cost beginning this month.
        :type start_month: datetime
        :param view: String to specify whether cost is broken down at a parent-org level or at the sub-org level. Available views are ``summary`` and ``sub-org``.  Defaults to ``summary``.
        :type view: str, optional
        :param end_month: Datetime in ISO-8601 format, UTC, precise to month: ``[YYYY-MM]`` for cost ending this month.
        :type end_month: datetime, optional
        :param include_connected_accounts: Boolean to specify whether to include accounts connected to the current account as partner customers in the Datadog partner network program. Defaults to ``false``.
        :type include_connected_accounts: bool, optional
        :rtype: CostByOrgResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["start_month"] = start_month

        if view is not unset:
            kwargs["view"] = view

        if end_month is not unset:
            kwargs["end_month"] = end_month

        if include_connected_accounts is not unset:
            kwargs["include_connected_accounts"] = include_connected_accounts

        return self._get_historical_cost_by_org_endpoint.call_with_http_info(**kwargs)

    def get_hourly_usage(
        self,
        filter_timestamp_start: datetime,
        filter_product_families: str,
        *,
        filter_timestamp_end: Union[datetime, UnsetType] = unset,
        filter_include_descendants: Union[bool, UnsetType] = unset,
        filter_include_connected_accounts: Union[bool, UnsetType] = unset,
        filter_include_breakdown: Union[bool, UnsetType] = unset,
        filter_versions: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        page_next_record_id: Union[str, UnsetType] = unset,
    ) -> HourlyUsageResponse:
        """Get hourly usage by product family.

        Get hourly usage by product family.

        :param filter_timestamp_start: Datetime in ISO-8601 format, UTC, precise to hour: [YYYY-MM-DDThh] for usage beginning at this hour.
        :type filter_timestamp_start: datetime
        :param filter_product_families: Comma separated list of product families to retrieve. Available families are ``all`` , ``ai`` , ``analyzed_logs`` ,
            ``application_performance_monitoring`` , ``application_security`` , ``audit_trail`` , ``bits_ai`` , ``serverless`` , ``ci_app`` ,
            ``cloud_cost_management`` , ``cloud_siem`` , ``csm_container_enterprise`` , ``csm_host_enterprise`` , ``csm_host_pro`` , ``cspm`` ,
            ``custom_events`` , ``cws`` , ``data_observability`` , ``dbm`` , ``digital_experience_management`` , ``error_tracking`` ,
            ``fargate`` , ``infra_hosts`` , ``incident_management`` , ``indexed_logs`` , ``indexed_spans`` , ``infrastructure_monitoring`` ,
            ``ingested_spans`` , ``iot`` , ``lambda_traced_invocations`` , ``llm_observability`` , ``log_management`` , ``logs`` ,
            ``network_flows`` , ``network_hosts`` , ``network_monitoring`` , ``observability_pipelines`` , ``online_archive`` ,
            ``platform_capabilities`` , ``product_analytics`` , ``profiling`` , ``rum`` , ``rum_browser_sessions`` , ``rum_mobile_sessions`` ,
            ``sds`` , ``security`` , ``snmp`` , ``software_delivery`` , ``synthetics_api`` , ``synthetics_browser`` ,
            ``synthetics_mobile`` , ``synthetics_parallel_testing`` , ``timeseries`` , ``vuln_management`` and ``workflow_executions``.
            The following product family has been **deprecated** : ``audit_logs``.
        :type filter_product_families: str
        :param filter_timestamp_end: Datetime in ISO-8601 format, UTC, precise to hour: [YYYY-MM-DDThh] for usage ending **before** this hour.
        :type filter_timestamp_end: datetime, optional
        :param filter_include_descendants: Include child org usage in the response. Defaults to false.
        :type filter_include_descendants: bool, optional
        :param filter_include_connected_accounts: Boolean to specify whether to include accounts connected to the current account as partner customers in the Datadog partner network program. Defaults to false.
        :type filter_include_connected_accounts: bool, optional
        :param filter_include_breakdown: Include breakdown of usage by subcategories where applicable (for product family logs only). Defaults to false.
        :type filter_include_breakdown: bool, optional
        :param filter_versions: Comma separated list of product family versions to use in the format ``product_family:version``. For example,
            ``infra_hosts:1.0.0``. If this parameter is not used, the API will use the latest version of each requested
            product family. Currently all families have one version ``1.0.0``.
        :type filter_versions: str, optional
        :param page_limit: Maximum number of results to return (between 1 and 500) - defaults to 500 if limit not specified.
        :type page_limit: int, optional
        :param page_next_record_id: List following results with a next_record_id provided in the previous query.
        :type page_next_record_id: str, optional
        :rtype: HourlyUsageResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["filter_timestamp_start"] = filter_timestamp_start

        if filter_timestamp_end is not unset:
            kwargs["filter_timestamp_end"] = filter_timestamp_end

        kwargs["filter_product_families"] = filter_product_families

        if filter_include_descendants is not unset:
            kwargs["filter_include_descendants"] = filter_include_descendants

        if filter_include_connected_accounts is not unset:
            kwargs["filter_include_connected_accounts"] = filter_include_connected_accounts

        if filter_include_breakdown is not unset:
            kwargs["filter_include_breakdown"] = filter_include_breakdown

        if filter_versions is not unset:
            kwargs["filter_versions"] = filter_versions

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_next_record_id is not unset:
            kwargs["page_next_record_id"] = page_next_record_id

        return self._get_hourly_usage_endpoint.call_with_http_info(**kwargs)

    def get_monthly_cost_attribution(
        self,
        start_month: datetime,
        fields: str,
        *,
        end_month: Union[datetime, UnsetType] = unset,
        sort_direction: Union[SortDirection, UnsetType] = unset,
        sort_name: Union[str, UnsetType] = unset,
        tag_breakdown_keys: Union[str, UnsetType] = unset,
        next_record_id: Union[str, UnsetType] = unset,
        include_descendants: Union[bool, UnsetType] = unset,
    ) -> MonthlyCostAttributionResponse:
        """Get Monthly Cost Attribution.

        Get monthly cost attribution by tag across multi-org and single root-org accounts.
        Cost Attribution data for a given month becomes available no later than the 19th of the following month.
        This API endpoint is paginated. To make sure you receive all records, check if the value of ``next_record_id`` is
        set in the response. If it is, make another request and pass ``next_record_id`` as a parameter.
        Pseudo code example:

        .. code-block::

           response := GetMonthlyCostAttribution(start_month, end_month)
           cursor := response.metadata.pagination.next_record_id
           WHILE cursor != null BEGIN
             sleep(5 seconds)  # Avoid running into rate limit
             response := GetMonthlyCostAttribution(start_month, end_month, next_record_id=cursor)
             cursor := response.metadata.pagination.next_record_id
           END

        This endpoint is only accessible for
        `parent-level organizations <https://docs.datadoghq.com/account_management/multi_organization/>`_.
        This endpoint is not available in the US2-FED site.

        :param start_month: Datetime in ISO-8601 format, UTC, precise to month: ``[YYYY-MM]`` for cost beginning in this month.
        :type start_month: datetime
        :param fields: Comma-separated list specifying cost types (e.g., ``<billing_dimension>_on_demand_cost`` , ``<billing_dimension>_committed_cost`` , ``<billing_dimension>_total_cost`` ) and the
            proportions ( ``<billing_dimension>_percentage_in_org`` , ``<billing_dimension>_percentage_in_account`` ). Use ``*`` to retrieve all fields.
            Example: ``infra_host_on_demand_cost,infra_host_percentage_in_account``
            To obtain the complete list of active billing dimensions that can be used to replace
            ``<billing_dimension>`` in the field names, make a request to the `Get active billing dimensions API <https://docs.datadoghq.com/api/latest/usage-metering/#get-active-billing-dimensions-for-cost-attribution>`_.
        :type fields: str
        :param end_month: Datetime in ISO-8601 format, UTC, precise to month: ``[YYYY-MM]`` for cost ending this month.
        :type end_month: datetime, optional
        :param sort_direction: The direction to sort by: ``[desc, asc]``.
        :type sort_direction: SortDirection, optional
        :param sort_name: The billing dimension to sort by. Always sorted by total cost. Example: ``infra_host``.
        :type sort_name: str, optional
        :param tag_breakdown_keys: Comma separated list of tag keys used to group cost. If no value is provided the cost will not be broken down by tags.
            To see which tags are available, look for the value of ``tag_config_source`` in the API response.
        :type tag_breakdown_keys: str, optional
        :param next_record_id: List following results with a next_record_id provided in the previous query.
        :type next_record_id: str, optional
        :param include_descendants: Include child org cost in the response. Defaults to ``true``.
        :type include_descendants: bool, optional
        :rtype: MonthlyCostAttributionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["start_month"] = start_month

        if end_month is not unset:
            kwargs["end_month"] = end_month

        kwargs["fields"] = fields

        if sort_direction is not unset:
            kwargs["sort_direction"] = sort_direction

        if sort_name is not unset:
            kwargs["sort_name"] = sort_name

        if tag_breakdown_keys is not unset:
            kwargs["tag_breakdown_keys"] = tag_breakdown_keys

        if next_record_id is not unset:
            kwargs["next_record_id"] = next_record_id

        if include_descendants is not unset:
            kwargs["include_descendants"] = include_descendants

        return self._get_monthly_cost_attribution_endpoint.call_with_http_info(**kwargs)

    def get_my_temporary_grant_request(
        self,
        request_id: UUID,
    ) -> TemporaryGrantRequestResponse:
        """Get your temporary grant request.

        Read an owned request, its decision, and its linked grant state. Requires an authenticated human user. Service-account credentials are unsupported. Request status remains approved after expiry, revocation, or replacement.

        :param request_id: The temporary grant request UUID.
        :type request_id: UUID
        :rtype: TemporaryGrantRequestResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["request_id"] = request_id

        return self._get_my_temporary_grant_request_endpoint.call_with_http_info(**kwargs)

    def get_projected_cost(
        self,
        *,
        view: Union[str, UnsetType] = unset,
        include_connected_accounts: Union[bool, UnsetType] = unset,
    ) -> ProjectedCostResponse:
        """Get projected cost across your account.

        Get projected cost across multi-org and single root-org accounts.
        Projected cost data is only available for the current month and becomes available around the 12th of the month.

        This endpoint is only accessible for `parent-level organizations <https://docs.datadoghq.com/account_management/multi_organization/>`_.

        :param view: String to specify whether cost is broken down at a parent-org level or at the sub-org level. Available views are ``summary`` and ``sub-org``. Defaults to ``summary``.
        :type view: str, optional
        :param include_connected_accounts: Boolean to specify whether to include accounts connected to the current account as partner customers in the Datadog partner network program. Defaults to ``false``.
        :type include_connected_accounts: bool, optional
        :rtype: ProjectedCostResponse
        """
        kwargs: Dict[str, Any] = {}
        if view is not unset:
            kwargs["view"] = view

        if include_connected_accounts is not unset:
            kwargs["include_connected_accounts"] = include_connected_accounts

        return self._get_projected_cost_endpoint.call_with_http_info(**kwargs)

    def get_quota(
        self,
        quota_namespace: str,
        id: str,
        *,
        include_descendants: Union[bool, UnsetType] = unset,
    ) -> UsageQuotaResponse:
        """Get a usage quota.

        Returns a usage quota's current configuration by its opaque identifier. Scheduled limits are returned separately until they take effect, after which they are returned as the current limit.

        By default, you can retrieve quotas from your organization and authorized descendant organizations in the same data center. Set ``include_descendants=false`` to restrict access to your organization.

        A quota remains readable after its associated user, role, or team is deleted. Requires ``billing_read`` or ``billing_edit``.

        :param quota_namespace: The product-specific namespace whose usage quotas are being managed.
        :type quota_namespace: str
        :param id: The opaque quota identifier returned by a previous list or create request. Clients must pass this value verbatim.
        :type id: str
        :param include_descendants: Allow access to authorized descendant organizations in the same data center. When false, an identifier belonging to any other organization returns 403. Defaults to true for ID-based operations to preserve existing descendant access.
        :type include_descendants: bool, optional
        :rtype: UsageQuotaResponse
        """
        kwargs: Dict[str, Any] = {}
        if include_descendants is not unset:
            kwargs["include_descendants"] = include_descendants

        kwargs["quota_namespace"] = quota_namespace

        kwargs["id"] = id

        return self._get_quota_endpoint.call_with_http_info(**kwargs)

    def get_temporary_grant_request(
        self,
        request_id: UUID,
    ) -> TemporaryGrantRequestResponse:
        """Get an organization temporary grant request.

        Read an organization request, justification, decision, and linked grant state. Requires Billing Edit. Requires an authenticated human user. Service-account credentials are unsupported. Request status remains approved after expiry, revocation, or replacement.

        :param request_id: The temporary grant request UUID.
        :type request_id: UUID
        :rtype: TemporaryGrantRequestResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["request_id"] = request_id

        return self._get_temporary_grant_request_endpoint.call_with_http_info(**kwargs)

    def get_usage_application_security_monitoring(
        self,
        start_hr: datetime,
        *,
        end_hr: Union[datetime, UnsetType] = unset,
    ) -> UsageApplicationSecurityMonitoringResponse:
        """Get hourly usage for application security. **Deprecated**.

        Get hourly usage for application security .
        **Note:** This endpoint has been deprecated. Hourly usage data for all products is now available in the `Get hourly usage by product family API <https://docs.datadoghq.com/api/latest/usage-metering/#get-hourly-usage-by-product-family>`_

        :param start_hr: Datetime in ISO-8601 format, UTC, precise to hour: ``[YYYY-MM-DDThh]`` for usage beginning at this hour.
        :type start_hr: datetime
        :param end_hr: Datetime in ISO-8601 format, UTC, precise to hour: ``[YYYY-MM-DDThh]`` for usage ending
            **before** this hour.
        :type end_hr: datetime, optional
        :rtype: UsageApplicationSecurityMonitoringResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["start_hr"] = start_hr

        if end_hr is not unset:
            kwargs["end_hr"] = end_hr

        warnings.warn("get_usage_application_security_monitoring is deprecated", DeprecationWarning, stacklevel=2)
        return self._get_usage_application_security_monitoring_endpoint.call_with_http_info(**kwargs)

    def get_usage_attribution_types(
        self,
    ) -> UsageAttributionTypesResponse:
        """Get usage attribution types.

        Get usage attribution types.

        :rtype: UsageAttributionTypesResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_usage_attribution_types_endpoint.call_with_http_info(**kwargs)

    def get_usage_lambda_traced_invocations(
        self,
        start_hr: datetime,
        *,
        end_hr: Union[datetime, UnsetType] = unset,
    ) -> UsageLambdaTracedInvocationsResponse:
        """Get hourly usage for Lambda traced invocations. **Deprecated**.

        Get hourly usage for Lambda traced invocations.
        **Note:** This endpoint has been deprecated.. Hourly usage data for all products is now available in the `Get hourly usage by product family API <https://docs.datadoghq.com/api/latest/usage-metering/#get-hourly-usage-by-product-family>`_

        :param start_hr: Datetime in ISO-8601 format, UTC, precise to hour: ``[YYYY-MM-DDThh]`` for usage beginning at this hour.
        :type start_hr: datetime
        :param end_hr: Datetime in ISO-8601 format, UTC, precise to hour: ``[YYYY-MM-DDThh]`` for usage ending
            **before** this hour.
        :type end_hr: datetime, optional
        :rtype: UsageLambdaTracedInvocationsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["start_hr"] = start_hr

        if end_hr is not unset:
            kwargs["end_hr"] = end_hr

        warnings.warn("get_usage_lambda_traced_invocations is deprecated", DeprecationWarning, stacklevel=2)
        return self._get_usage_lambda_traced_invocations_endpoint.call_with_http_info(**kwargs)

    def get_usage_monthly_resources(
        self,
        filter_billing_dimension: str,
        filter_month: str,
        filter_view: MonthlyResourcesView,
        *,
        filter_include_descendants: Union[bool, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        page_next_record_id: Union[str, UnsetType] = unset,
    ) -> MonthlyResourcesResponse:
        """Get monthly usage by resource.

        Get resource-level usage for a billing dimension and month, using the same
        data as the resource breakdown in Plan & Usage. Supports all host and
        non-host resource types available in that breakdown. Availability depends
        on the billing dimension and the organization's usage data.

        Results are scoped to the authenticated organization. Set ``filter[include_descendants]``
        to ``true`` to also return usage from its descendant organizations in all regions.

        Set ``filter[view]`` to ``billable`` to return resources that contribute to billable usage.
        For dimensions billed at the 99th percentile, this view returns resources at the
        selected billing hour. For sum-based dimensions, it returns monthly resource usage.
        Set ``filter[view]`` to ``all`` to return the full monthly resource breakdown. Requests
        for unsupported billing dimensions, or dimensions configured with an unsupported
        billing aggregation method, return a ``400 Bad Request`` error.

        To get the next page of results, pass the ``meta.pagination.next_record_id`` value
        from the previous response as ``page[next_record_id]`` , and keep all filters unchanged.
        A null cursor indicates the last page. Paginated responses contain at most
        ``page[limit]`` resource records, including queries across descendant organizations.

        Exception: for any billing dimension billed at the 99th percentile,
        ``filter[view]=billable`` returns the complete resource breakdown in one response,
        including requested descendants. Eligibility depends on the organization's
        billing configuration for the requested dimension and month, not on the product
        name. For these queries, ``page[limit]`` and ``page[next_record_id]`` are ignored, and
        ``meta.pagination.next_record_id`` is null. Sum-based usage and ``filter[view]=all``
        remain paginated.

        :param filter_billing_dimension: Billing dimension to retrieve, such as ``infra_host`` , ``indexed_points`` , or ``logs_indexed_30day``.
        :type filter_billing_dimension: str
        :param filter_month: Month of usage to retrieve in ``YYYY-MM`` format.
        :type filter_month: str
        :param filter_view: Set to ``billable`` to return resources that contribute to billable usage, or ``all``
            to return the full monthly resource breakdown.
        :type filter_view: MonthlyResourcesView
        :param filter_include_descendants: Include usage for descendant organizations of the authenticated organization.
        :type filter_include_descendants: bool, optional
        :param page_limit: Maximum number of resource records per paginated response. Must be a positive integer.
            Values above 100,000 are capped at 100,000. Ignored for billable queries using
            99th-percentile billing, which return the complete result in one response.
        :type page_limit: int, optional
        :param page_next_record_id: Opaque cursor from ``meta.pagination.next_record_id`` in the previous response.
            Omit for the first request. Ignored for billable queries using 99th-percentile
            billing, which always return the complete result.
        :type page_next_record_id: str, optional
        :rtype: MonthlyResourcesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["filter_billing_dimension"] = filter_billing_dimension

        kwargs["filter_month"] = filter_month

        kwargs["filter_view"] = filter_view

        if filter_include_descendants is not unset:
            kwargs["filter_include_descendants"] = filter_include_descendants

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_next_record_id is not unset:
            kwargs["page_next_record_id"] = page_next_record_id

        return self._get_usage_monthly_resources_endpoint.call_with_http_info(**kwargs)

    def get_usage_observability_pipelines(
        self,
        start_hr: datetime,
        *,
        end_hr: Union[datetime, UnsetType] = unset,
    ) -> UsageObservabilityPipelinesResponse:
        """Get hourly usage for observability pipelines. **Deprecated**.

        Get hourly usage for observability pipelines.
        **Note:** This endpoint has been deprecated. Hourly usage data for all products is now available in the `Get hourly usage by product family API <https://docs.datadoghq.com/api/latest/usage-metering/#get-hourly-usage-by-product-family>`_

        :param start_hr: Datetime in ISO-8601 format, UTC, precise to hour: ``[YYYY-MM-DDThh]`` for usage beginning at this hour.
        :type start_hr: datetime
        :param end_hr: Datetime in ISO-8601 format, UTC, precise to hour: ``[YYYY-MM-DDThh]`` for usage ending
            **before** this hour.
        :type end_hr: datetime, optional
        :rtype: UsageObservabilityPipelinesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["start_hr"] = start_hr

        if end_hr is not unset:
            kwargs["end_hr"] = end_hr

        warnings.warn("get_usage_observability_pipelines is deprecated", DeprecationWarning, stacklevel=2)
        return self._get_usage_observability_pipelines_endpoint.call_with_http_info(**kwargs)

    def get_usage_summary_available_fields(
        self,
    ) -> UsageSummaryAvailableFieldsResponse:
        """Get available fields for usage summary.

        List the field names returned by ``GET /api/v1/usage/summary`` at each of its
        three response levels. Each list contains every key the data endpoint
        emits—both typed fields declared in the OpenAPI spec and untyped keys
        exposed through ``additionalProperties`` (the latter used for billing
        dimensions and usage types added after the v1 schema freeze).

        This endpoint is only accessible for `parent-level organizations <https://docs.datadoghq.com/account_management/multi_organization/>`_.

        Go example:

        .. code-block:: go

           fields, _, err := api.GetUsageSummaryAvailableFields(ctx)
           attr := fields.Data.GetAttributes()

           // resp is the *UsageSummaryResponse returned by api.GetUsageSummary(ctx, ...)
           // Layer 1: UsageSummaryResponse
           for _, key := range attr.GetResponseFields() {
               if val, ok := resp.AdditionalProperties[key]; ok {
                   fmt.Println(key, val.(json.Number))
               }
           }
           // Layer 2: UsageSummaryDate (per month)
           for _, date := range resp.GetUsage() {
               for _, key := range attr.GetDateFields() {
                   if val, ok := date.AdditionalProperties[key]; ok {
                       fmt.Println(key, val.(json.Number))
                   }
               }
               // Layer 3: UsageSummaryDateOrg (per org per month)
               for _, org := range date.GetOrgs() {
                   for _, key := range attr.GetDateOrgFields() {
                       if val, ok := org.AdditionalProperties[key]; ok {
                           fmt.Println(key, val.(json.Number))
                       }
                   }
               }
           }

        :rtype: UsageSummaryAvailableFieldsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_usage_summary_available_fields_endpoint.call_with_http_info(**kwargs)

    def list_my_temporary_grant_requests(
        self,
        *,
        filter_status: Union[TemporaryGrantRequestStatus, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        page_cursor: Union[UUID, UnsetType] = unset,
    ) -> TemporaryGrantRequestListResponse:
        """List your temporary grant requests.

        List the authenticated user's own requests, including decided requests. Other users' requests are never included. Requires an authenticated human user. Service-account credentials aren't supported. Request status remains approved after the grant's expiry, revocation, or replacement.

        :param filter_status: Optional status. Defaults to all statuses.
        :type filter_status: TemporaryGrantRequestStatus, optional
        :param page_limit: Page size, from 1 to 100.
        :type page_limit: int, optional
        :param page_cursor: UUID cursor from meta.page.next_cursor.
        :type page_cursor: UUID, optional
        :rtype: TemporaryGrantRequestListResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        return self._list_my_temporary_grant_requests_endpoint.call_with_http_info(**kwargs)

    def list_my_temporary_grant_requests_with_pagination(
        self,
        *,
        filter_status: Union[TemporaryGrantRequestStatus, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        page_cursor: Union[UUID, UnsetType] = unset,
    ) -> collections.abc.Iterable[TemporaryGrantRequestData]:
        """List your temporary grant requests.

        Provide a paginated version of :meth:`list_my_temporary_grant_requests`, returning all items.

        :param filter_status: Optional status. Defaults to all statuses.
        :type filter_status: TemporaryGrantRequestStatus, optional
        :param page_limit: Page size, from 1 to 100.
        :type page_limit: int, optional
        :param page_cursor: UUID cursor from meta.page.next_cursor.
        :type page_cursor: UUID, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[TemporaryGrantRequestData]
        """
        kwargs: Dict[str, Any] = {}
        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        local_page_size = get_attribute_from_path(kwargs, "page_limit", 50)
        endpoint = self._list_my_temporary_grant_requests_endpoint
        set_attribute_from_path(kwargs, "page_limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "page_cursor",
            "cursor_path": "meta.page.next_cursor",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_quotas(
        self,
        quota_namespace: str,
        *,
        include_descendants: Union[bool, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> UsageQuotasListResponse:
        """List usage quotas.

        Lists usage quotas for the caller's organization in a quota namespace. You can optionally include
        descendant organizations in the same data center as the caller. Requires the ``billing_read`` or
        ``billing_edit`` permission.

        :param quota_namespace: The product-specific namespace whose usage quotas are being managed.
        :type quota_namespace: str
        :param include_descendants: Whether to include quotas configured on descendant organizations in the caller's organization hierarchy. Only descendants in the same data center are supported.
        :type include_descendants: bool, optional
        :param page_cursor: An opaque cursor from a previous response's ``meta.page.next_cursor`` used to retrieve the next page.
        :type page_cursor: str, optional
        :param page_limit: The number of usage quotas to return per page.
        :type page_limit: int, optional
        :rtype: UsageQuotasListResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["quota_namespace"] = quota_namespace

        if include_descendants is not unset:
            kwargs["include_descendants"] = include_descendants

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        return self._list_quotas_endpoint.call_with_http_info(**kwargs)

    def list_quotas_with_pagination(
        self,
        quota_namespace: str,
        *,
        include_descendants: Union[bool, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> collections.abc.Iterable[UsageQuotaResponseData]:
        """List usage quotas.

        Provide a paginated version of :meth:`list_quotas`, returning all items.

        :param quota_namespace: The product-specific namespace whose usage quotas are being managed.
        :type quota_namespace: str
        :param include_descendants: Whether to include quotas configured on descendant organizations in the caller's organization hierarchy. Only descendants in the same data center are supported.
        :type include_descendants: bool, optional
        :param page_cursor: An opaque cursor from a previous response's ``meta.page.next_cursor`` used to retrieve the next page.
        :type page_cursor: str, optional
        :param page_limit: The number of usage quotas to return per page.
        :type page_limit: int, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[UsageQuotaResponseData]
        """
        kwargs: Dict[str, Any] = {}
        kwargs["quota_namespace"] = quota_namespace

        if include_descendants is not unset:
            kwargs["include_descendants"] = include_descendants

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        local_page_size = get_attribute_from_path(kwargs, "page_limit", 100)
        endpoint = self._list_quotas_endpoint
        set_attribute_from_path(kwargs, "page_limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "page_cursor",
            "cursor_path": "meta.page.next_cursor",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_temporary_grant_requests(
        self,
        *,
        filter_status: Union[TemporaryGrantRequestStatus, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        page_cursor: Union[UUID, UnsetType] = unset,
        filter_requested_by_user_id: Union[UUID, UnsetType] = unset,
    ) -> TemporaryGrantRequestListResponse:
        """List organization temporary grant requests.

        List all request statuses within the authenticated organization. Filter by pending status for the review queue. Requires Billing Edit, including for reads. Requires an authenticated human user. Service-account credentials are unsupported. Request status remains approved after expiry, revocation, or replacement.

        :param filter_status: Optional status. Defaults to all statuses.
        :type filter_status: TemporaryGrantRequestStatus, optional
        :param page_limit: Page size, from 1 to 100.
        :type page_limit: int, optional
        :param page_cursor: UUID cursor from meta.page.next_cursor.
        :type page_cursor: UUID, optional
        :param filter_requested_by_user_id: Filter by requester UUID within the authenticated organization.
        :type filter_requested_by_user_id: UUID, optional
        :rtype: TemporaryGrantRequestListResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if filter_requested_by_user_id is not unset:
            kwargs["filter_requested_by_user_id"] = filter_requested_by_user_id

        return self._list_temporary_grant_requests_endpoint.call_with_http_info(**kwargs)

    def list_temporary_grant_requests_with_pagination(
        self,
        *,
        filter_status: Union[TemporaryGrantRequestStatus, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        page_cursor: Union[UUID, UnsetType] = unset,
        filter_requested_by_user_id: Union[UUID, UnsetType] = unset,
    ) -> collections.abc.Iterable[TemporaryGrantRequestData]:
        """List organization temporary grant requests.

        Provide a paginated version of :meth:`list_temporary_grant_requests`, returning all items.

        :param filter_status: Optional status. Defaults to all statuses.
        :type filter_status: TemporaryGrantRequestStatus, optional
        :param page_limit: Page size, from 1 to 100.
        :type page_limit: int, optional
        :param page_cursor: UUID cursor from meta.page.next_cursor.
        :type page_cursor: UUID, optional
        :param filter_requested_by_user_id: Filter by requester UUID within the authenticated organization.
        :type filter_requested_by_user_id: UUID, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[TemporaryGrantRequestData]
        """
        kwargs: Dict[str, Any] = {}
        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if filter_requested_by_user_id is not unset:
            kwargs["filter_requested_by_user_id"] = filter_requested_by_user_id

        local_page_size = get_attribute_from_path(kwargs, "page_limit", 50)
        endpoint = self._list_temporary_grant_requests_endpoint
        set_attribute_from_path(kwargs, "page_limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "page_cursor",
            "cursor_path": "meta.page.next_cursor",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def update_quota(
        self,
        quota_namespace: str,
        id: str,
        body: UsageQuotaUpdateRequest,
        *,
        include_descendants: Union[bool, UnsetType] = unset,
    ) -> UsageQuotaResponse:
        """Update a usage quota.

        Updates the supplied fields on a usage quota. Setting ``enforced=false`` clears any pending change atomically, including when enforcement is already disabled. Other immediate updates preserve future pending changes when ``pending_usage_limit`` is omitted. For an organization-wide quota, ``pending_usage_limit`` schedules a limit for the next usage period. The quota must belong to the caller's organization or one of its descendants, and its opaque identifier must belong to the requested quota namespace. Requires the ``billing_edit`` permission.

        :param quota_namespace: The product-specific namespace whose usage quotas are being managed.
        :type quota_namespace: str
        :param id: The opaque quota identifier returned by a previous list or create request. Clients must pass this value verbatim.
        :type id: str
        :param body: The usage quota fields to update. Omitting an attribute leaves its current value unchanged.
        :type body: UsageQuotaUpdateRequest
        :param include_descendants: Allow access to authorized descendant organizations in the same data center. When false, an identifier belonging to any other organization returns 403. Defaults to true for ID-based operations to preserve existing descendant access.
        :type include_descendants: bool, optional
        :rtype: UsageQuotaResponse
        """
        kwargs: Dict[str, Any] = {}
        if include_descendants is not unset:
            kwargs["include_descendants"] = include_descendants

        kwargs["quota_namespace"] = quota_namespace

        kwargs["id"] = id

        kwargs["body"] = body

        return self._update_quota_endpoint.call_with_http_info(**kwargs)

    def update_temporary_grant_request(
        self,
        request_id: UUID,
        body: TemporaryGrantRequestDecisionRequest,
    ) -> TemporaryGrantRequestResponse:
        """Decide a temporary grant request.

        Approve or deny the submitted terms, which are immutable. Approval atomically writes the grant, audit record, and request decision. An expired request can't be approved. Requires the Billing Edit permission. Requires an authenticated human user. Service-account credentials aren't supported. Request status remains approved after the grant's expiry, revocation, or replacement.

        :param request_id: The temporary grant request UUID.
        :type request_id: UUID
        :type body: TemporaryGrantRequestDecisionRequest
        :rtype: TemporaryGrantRequestResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["request_id"] = request_id

        kwargs["body"] = body

        return self._update_temporary_grant_request_endpoint.call_with_http_info(**kwargs)
