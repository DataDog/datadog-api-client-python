# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

import collections
from typing import Any, Dict, Union

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.model_utils import (
    set_attribute_from_path,
    get_attribute_from_path,
    UnsetType,
    unset,
    UUID,
)
from datadog_api_client.v2.model.metrics_and_metric_tag_configurations_response import (
    MetricsAndMetricTagConfigurationsResponse,
)
from datadog_api_client.v2.model.metric_tag_configuration_metric_type_category import (
    MetricTagConfigurationMetricTypeCategory,
)
from datadog_api_client.v2.model.metrics_and_metric_tag_configurations import MetricsAndMetricTagConfigurations
from datadog_api_client.v2.model.derived_metric_response import DerivedMetricResponse
from datadog_api_client.v2.model.derived_metric_create_request import DerivedMetricCreateRequest
from datadog_api_client.v2.model.historical_metrics_configuration_response import HistoricalMetricsConfigurationResponse
from datadog_api_client.v2.model.historical_metrics_configuration_create_request import (
    HistoricalMetricsConfigurationCreateRequest,
)
from datadog_api_client.v2.model.tag_indexing_rule_exemptions_response import TagIndexingRuleExemptionsResponse
from datadog_api_client.v2.model.tag_indexing_rule_exemption_sort import TagIndexingRuleExemptionSort
from datadog_api_client.v2.model.tag_indexing_rule_exemption_data import TagIndexingRuleExemptionData
from datadog_api_client.v2.model.metric_metadata_list_response import MetricMetadataListResponse
from datadog_api_client.v2.model.metric_tag_aggregation_estimate_list_response import (
    MetricTagAggregationEstimateListResponse,
)
from datadog_api_client.v2.model.metric_tag_aggregation_rule_list_response import MetricTagAggregationRuleListResponse
from datadog_api_client.v2.model.metric_tag_aggregation_rule_mutation_response import (
    MetricTagAggregationRuleMutationResponse,
)
from datadog_api_client.v2.model.metric_tag_aggregation_rule_create_request import MetricTagAggregationRuleCreateRequest
from datadog_api_client.v2.model.metric_tag_aggregation_rule_response import MetricTagAggregationRuleResponse
from datadog_api_client.v2.model.metric_tag_aggregation_rule_update_request import MetricTagAggregationRuleUpdateRequest
from datadog_api_client.v2.model.tag_indexing_rules_response import TagIndexingRulesResponse
from datadog_api_client.v2.model.tag_indexing_rule_response import TagIndexingRuleResponse
from datadog_api_client.v2.model.tag_indexing_rule_create_request import TagIndexingRuleCreateRequest
from datadog_api_client.v2.model.tag_indexing_rule_order_request import TagIndexingRuleOrderRequest
from datadog_api_client.v2.model.tag_indexing_rule_update_request import TagIndexingRuleUpdateRequest
from datadog_api_client.v2.model.metric_suggested_tags_and_aggregations_response import (
    MetricSuggestedTagsAndAggregationsResponse,
)
from datadog_api_client.v2.model.metric_all_tags_response import MetricAllTagsResponse
from datadog_api_client.v2.model.metric_assets_response import MetricAssetsResponse
from datadog_api_client.v2.model.metric_estimate_response import MetricEstimateResponse
from datadog_api_client.v2.model.metric_percentile_aggregation_response import MetricPercentileAggregationResponse
from datadog_api_client.v2.model.metric_percentile_aggregation_request import MetricPercentileAggregationRequest
from datadog_api_client.v2.model.metric_tag_cardinalities_response import MetricTagCardinalitiesResponse
from datadog_api_client.v2.model.tag_indexing_rule_exemption_response import TagIndexingRuleExemptionResponse
from datadog_api_client.v2.model.tag_indexing_rule_exemption_create_request import TagIndexingRuleExemptionCreateRequest
from datadog_api_client.v2.model.tag_indexing_rule_exemption_update_request import TagIndexingRuleExemptionUpdateRequest
from datadog_api_client.v2.model.metric_tag_configuration_response import MetricTagConfigurationResponse
from datadog_api_client.v2.model.metric_tag_configuration_update_request import MetricTagConfigurationUpdateRequest
from datadog_api_client.v2.model.metric_tag_configuration_create_request import MetricTagConfigurationCreateRequest
from datadog_api_client.v2.model.metric_volumes_response import MetricVolumesResponse
from datadog_api_client.v2.model.scalar_formula_query_response import ScalarFormulaQueryResponse
from datadog_api_client.v2.model.scalar_formula_query_request import ScalarFormulaQueryRequest
from datadog_api_client.v2.model.timeseries_formula_query_response import TimeseriesFormulaQueryResponse
from datadog_api_client.v2.model.timeseries_formula_query_request import TimeseriesFormulaQueryRequest
from datadog_api_client.v2.model.intake_payload_accepted import IntakePayloadAccepted
from datadog_api_client.v2.model.metric_content_encoding import MetricContentEncoding
from datadog_api_client.v2.model.metric_payload import MetricPayload


class MetricsApi:
    """
    The metrics endpoint allows you to:

    * Post metrics data so it can be graphed on Datadog’s dashboards
    * Query metrics from any time period (timeseries and scalar)
    * Modify tag configurations for metrics
    * View tags and volumes for metrics

    **Note** : A graph can only contain a set number of points
    and as the timeframe over which a metric is viewed increases,
    aggregation between points occurs to stay below that set number.

    The Post, Patch, and Delete ``manage_tags`` API methods can only be performed by
    a user who has the ``Manage Tags for Metrics`` permission.

    See the `Metrics page <https://docs.datadoghq.com/metrics/>`_ for more information.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_derived_metric_endpoint = _Endpoint(
            settings={
                "response_type": (DerivedMetricResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/derived-metrics",
                "operation_id": "create_derived_metric",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (DerivedMetricCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_historical_metrics_configuration_endpoint = _Endpoint(
            settings={
                "response_type": (HistoricalMetricsConfigurationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/historical-metrics-configurations",
                "operation_id": "create_historical_metrics_configuration",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (HistoricalMetricsConfigurationCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_tag_aggregation_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MetricTagAggregationRuleMutationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/tag-aggregation-rules",
                "operation_id": "create_tag_aggregation_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (MetricTagAggregationRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_tag_configuration_endpoint = _Endpoint(
            settings={
                "response_type": (MetricTagConfigurationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/tags",
                "operation_id": "create_tag_configuration",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (MetricTagConfigurationCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_tag_indexing_rule_endpoint = _Endpoint(
            settings={
                "response_type": (TagIndexingRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/tag-indexing-rules",
                "operation_id": "create_tag_indexing_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TagIndexingRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_tag_indexing_rule_exemption_endpoint = _Endpoint(
            settings={
                "response_type": (TagIndexingRuleExemptionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/tag-indexing-rule-exemptions",
                "operation_id": "create_tag_indexing_rule_exemption",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (TagIndexingRuleExemptionCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_derived_metric_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/derived-metrics/{metric_name}",
                "operation_id": "delete_derived_metric",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_historical_metrics_configuration_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/historical-metrics-configurations/{metric_name}",
                "operation_id": "delete_historical_metrics_configuration",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_metric_percentile_aggregations_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/percentile-aggregations",
                "operation_id": "delete_metric_percentile_aggregations",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_tag_aggregation_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/tag-aggregation-rules/{id}",
                "operation_id": "delete_tag_aggregation_rule",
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

        self._delete_tag_configuration_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/tags",
                "operation_id": "delete_tag_configuration",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_tag_indexing_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/tag-indexing-rules/{id}",
                "operation_id": "delete_tag_indexing_rule",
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

        self._delete_tag_indexing_rule_exemption_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/tag-indexing-rule-exemptions",
                "operation_id": "delete_tag_indexing_rule_exemption",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._estimate_metrics_output_series_endpoint = _Endpoint(
            settings={
                "response_type": (MetricEstimateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/estimate",
                "operation_id": "estimate_metrics_output_series",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
                "filter_groups": {
                    "openapi_types": (str,),
                    "attribute": "filter[groups]",
                    "location": "query",
                },
                "filter_exclude_tags_mode": {
                    "openapi_types": (bool,),
                    "attribute": "filter[exclude_tags_mode]",
                    "location": "query",
                },
                "filter_hours_ago": {
                    "validation": {
                        "inclusive_maximum": 2147483647,
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "filter[hours_ago]",
                    "location": "query",
                },
                "filter_num_aggregations": {
                    "validation": {
                        "inclusive_maximum": 9,
                    },
                    "openapi_types": (int,),
                    "attribute": "filter[num_aggregations]",
                    "location": "query",
                },
                "filter_pct": {
                    "openapi_types": (bool,),
                    "attribute": "filter[pct]",
                    "location": "query",
                },
                "filter_timespan_h": {
                    "validation": {
                        "inclusive_maximum": 2147483647,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "filter[timespan_h]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_derived_metric_endpoint = _Endpoint(
            settings={
                "response_type": (DerivedMetricResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/derived-metrics/{metric_name}",
                "operation_id": "get_derived_metric",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_historical_metrics_configuration_endpoint = _Endpoint(
            settings={
                "response_type": (HistoricalMetricsConfigurationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/historical-metrics-configurations/{metric_name}",
                "operation_id": "get_historical_metrics_configuration",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_metric_percentile_aggregations_endpoint = _Endpoint(
            settings={
                "response_type": (MetricPercentileAggregationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/percentile-aggregations",
                "operation_id": "get_metric_percentile_aggregations",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_metric_tag_cardinality_details_endpoint = _Endpoint(
            settings={
                "response_type": (MetricTagCardinalitiesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/tag-cardinalities",
                "operation_id": "get_metric_tag_cardinality_details",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_tag_aggregation_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MetricTagAggregationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/tag-aggregation-rules/{id}",
                "operation_id": "get_tag_aggregation_rule",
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
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 50000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "filter_search": {
                    "validation": {
                        "max_length": 200,
                    },
                    "openapi_types": (str,),
                    "attribute": "filter[search]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_tag_indexing_rule_endpoint = _Endpoint(
            settings={
                "response_type": (TagIndexingRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/tag-indexing-rules/{id}",
                "operation_id": "get_tag_indexing_rule",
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

        self._get_tag_indexing_rule_exemption_endpoint = _Endpoint(
            settings={
                "response_type": (TagIndexingRuleExemptionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/tag-indexing-rule-exemptions",
                "operation_id": "get_tag_indexing_rule_exemption",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_active_metric_configurations_endpoint = _Endpoint(
            settings={
                "response_type": (MetricSuggestedTagsAndAggregationsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/active-configurations",
                "operation_id": "list_active_metric_configurations",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
                "window_seconds": {
                    "openapi_types": (int,),
                    "attribute": "window[seconds]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_metric_assets_endpoint = _Endpoint(
            settings={
                "response_type": (MetricAssetsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/assets",
                "operation_id": "list_metric_assets",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_metric_metadata_endpoint = _Endpoint(
            settings={
                "response_type": (MetricMetadataListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/metadata",
                "operation_id": "list_metric_metadata",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_metric_name": {
                    "required": True,
                    "validation": {
                        "max_length": 17549,
                    },
                    "openapi_types": (str,),
                    "attribute": "filter[metric_name]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_metric_tag_aggregation_estimates_endpoint = _Endpoint(
            settings={
                "response_type": (MetricTagAggregationEstimateListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/tag-aggregation-estimates",
                "operation_id": "list_metric_tag_aggregation_estimates",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "filter[metric_name]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_tag_aggregation_rules_endpoint = _Endpoint(
            settings={
                "response_type": (MetricTagAggregationRuleListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/tag-aggregation-rules",
                "operation_id": "list_tag_aggregation_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_tag_configuration_by_name_endpoint = _Endpoint(
            settings={
                "response_type": (MetricTagConfigurationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/tags",
                "operation_id": "list_tag_configuration_by_name",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_tag_configurations_endpoint = _Endpoint(
            settings={
                "response_type": (MetricsAndMetricTagConfigurationsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics",
                "operation_id": "list_tag_configurations",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_configured": {
                    "openapi_types": (bool,),
                    "attribute": "filter[configured]",
                    "location": "query",
                },
                "filter_is_configurable": {
                    "openapi_types": (bool,),
                    "attribute": "filter[is_configurable]",
                    "location": "query",
                },
                "filter_is_custom": {
                    "openapi_types": (bool,),
                    "attribute": "filter[is_custom]",
                    "location": "query",
                },
                "filter_tags_configured": {
                    "openapi_types": (str,),
                    "attribute": "filter[tags_configured]",
                    "location": "query",
                },
                "filter_metric_type": {
                    "openapi_types": (MetricTagConfigurationMetricTypeCategory,),
                    "attribute": "filter[metric_type]",
                    "location": "query",
                },
                "filter_include_percentiles": {
                    "openapi_types": (bool,),
                    "attribute": "filter[include_percentiles]",
                    "location": "query",
                },
                "filter_queried": {
                    "openapi_types": (bool,),
                    "attribute": "filter[queried]",
                    "location": "query",
                },
                "filter_queried_window_seconds": {
                    "validation": {
                        "inclusive_maximum": 15552000,
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "filter[queried][window][seconds]",
                    "location": "query",
                },
                "filter_tags": {
                    "openapi_types": (str,),
                    "attribute": "filter[tags]",
                    "location": "query",
                },
                "filter_related_assets": {
                    "openapi_types": (bool,),
                    "attribute": "filter[related_assets]",
                    "location": "query",
                },
                "filter_metrics_id": {
                    "validation": {
                        "max_length": 200,
                    },
                    "openapi_types": (str,),
                    "attribute": "filter[metrics.id]",
                    "location": "query",
                },
                "filter_historical_metrics": {
                    "openapi_types": (bool,),
                    "attribute": "filter[historical_metrics]",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
                    "location": "query",
                },
                "window_seconds": {
                    "validation": {
                        "inclusive_maximum": 5184000,
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "window[seconds]",
                    "location": "query",
                },
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 10000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_cursor": {
                    "openapi_types": (str,),
                    "attribute": "page[cursor]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_tag_indexing_rule_exemptions_endpoint = _Endpoint(
            settings={
                "response_type": (TagIndexingRuleExemptionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/list-tag-indexing-rule-exemptions",
                "operation_id": "list_tag_indexing_rule_exemptions",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_metric_prefix": {
                    "openapi_types": (str,),
                    "attribute": "filter[metric_prefix]",
                    "location": "query",
                },
                "filter_safe": {
                    "openapi_types": (bool,),
                    "attribute": "filter[safe]",
                    "location": "query",
                },
                "filter_tag_indexing_rule_id": {
                    "openapi_types": (UUID,),
                    "attribute": "filter[tag_indexing_rule_id]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (TagIndexingRuleExemptionSort,),
                    "attribute": "sort",
                    "location": "query",
                },
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 10000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_cursor": {
                    "openapi_types": (str,),
                    "attribute": "page[cursor]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_tag_indexing_rules_endpoint = _Endpoint(
            settings={
                "response_type": (TagIndexingRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/tag-indexing-rules",
                "operation_id": "list_tag_indexing_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_limit": {
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "page_offset": {
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "search": {
                    "openapi_types": (str,),
                    "attribute": "search",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_tag_indexing_rules_for_metric_endpoint = _Endpoint(
            settings={
                "response_type": (TagIndexingRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/tag-indexing-rules",
                "operation_id": "list_tag_indexing_rules_for_metric",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_tags_by_metric_name_endpoint = _Endpoint(
            settings={
                "response_type": (MetricAllTagsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/all-tags",
                "operation_id": "list_tags_by_metric_name",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
                "window_seconds": {
                    "openapi_types": (int,),
                    "attribute": "window[seconds]",
                    "location": "query",
                },
                "filter_tags": {
                    "openapi_types": (str,),
                    "attribute": "filter[tags]",
                    "location": "query",
                },
                "filter_match": {
                    "openapi_types": (str,),
                    "attribute": "filter[match]",
                    "location": "query",
                },
                "filter_include_tag_values": {
                    "openapi_types": (bool,),
                    "attribute": "filter[include_tag_values]",
                    "location": "query",
                },
                "filter_allow_partial": {
                    "openapi_types": (bool,),
                    "attribute": "filter[allow_partial]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 1000000,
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

        self._list_volumes_by_metric_name_endpoint = _Endpoint(
            settings={
                "response_type": (MetricVolumesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/volumes",
                "operation_id": "list_volumes_by_metric_name",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
                "window_seconds": {
                    "openapi_types": (int,),
                    "attribute": "window[seconds]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._query_scalar_data_endpoint = _Endpoint(
            settings={
                "response_type": (ScalarFormulaQueryResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/query/scalar",
                "operation_id": "query_scalar_data",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ScalarFormulaQueryRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._query_timeseries_data_endpoint = _Endpoint(
            settings={
                "response_type": (TimeseriesFormulaQueryResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/query/timeseries",
                "operation_id": "query_timeseries_data",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TimeseriesFormulaQueryRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._reorder_tag_indexing_rules_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/tag-indexing-rules/order",
                "operation_id": "reorder_tag_indexing_rules",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TagIndexingRuleOrderRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._submit_metrics_endpoint = _Endpoint(
            settings={
                "response_type": (IntakePayloadAccepted,),
                "auth": ["apiKeyAuth"],
                "endpoint_path": "/api/v2/series",
                "operation_id": "submit_metrics",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "content_encoding": {
                    "openapi_types": (MetricContentEncoding,),
                    "attribute": "Content-Encoding",
                    "location": "header",
                },
                "body": {
                    "required": True,
                    "openapi_types": (MetricPayload,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_derived_metric_endpoint = _Endpoint(
            settings={
                "response_type": (DerivedMetricResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/derived-metrics/{metric_name}",
                "operation_id": "update_derived_metric",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (DerivedMetricCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_metric_percentile_aggregations_endpoint = _Endpoint(
            settings={
                "response_type": (MetricPercentileAggregationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/percentile-aggregations",
                "operation_id": "update_metric_percentile_aggregations",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (MetricPercentileAggregationRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_tag_aggregation_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MetricTagAggregationRuleMutationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/tag-aggregation-rules/{id}",
                "operation_id": "update_tag_aggregation_rule",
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
                    "openapi_types": (MetricTagAggregationRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_tag_configuration_endpoint = _Endpoint(
            settings={
                "response_type": (MetricTagConfigurationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/tags",
                "operation_id": "update_tag_configuration",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (MetricTagConfigurationUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_tag_indexing_rule_endpoint = _Endpoint(
            settings={
                "response_type": (TagIndexingRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/tag-indexing-rules/{id}",
                "operation_id": "update_tag_indexing_rule",
                "http_method": "PUT",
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
                    "openapi_types": (TagIndexingRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_tag_indexing_rule_exemption_endpoint = _Endpoint(
            settings={
                "response_type": (TagIndexingRuleExemptionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/{metric_name}/tag-indexing-rule-exemptions",
                "operation_id": "update_tag_indexing_rule_exemption",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "metric_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "metric_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (TagIndexingRuleExemptionUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_derived_metric(
        self,
        body: DerivedMetricCreateRequest,
    ) -> DerivedMetricResponse:
        """Create a derived metric.

        Create a derived metric for the org. The metric name is supplied as the resource ``id`` ,
        and the ``definition`` sets the formula and the queries the formula is computed from.
        Requires the ``Manage Tags for Metrics`` permission.

        :type body: DerivedMetricCreateRequest
        :rtype: DerivedMetricResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_derived_metric_endpoint.call_with_http_info(**kwargs)

    def create_historical_metrics_configuration(
        self,
        body: HistoricalMetricsConfigurationCreateRequest,
    ) -> HistoricalMetricsConfigurationResponse:
        """Enable historical metrics ingestion.

        Enable historical metrics ingestion for a metric. Idempotent:
        enabling an already-enabled metric returns 200 instead of 201. Not supported for
        distribution metrics, metrics with an existing tag configuration, or most standard
        (non-custom) metrics.

        :type body: HistoricalMetricsConfigurationCreateRequest
        :rtype: HistoricalMetricsConfigurationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_historical_metrics_configuration_endpoint.call_with_http_info(**kwargs)

    def create_tag_aggregation_rule(
        self,
        body: MetricTagAggregationRuleCreateRequest,
    ) -> MetricTagAggregationRuleMutationResponse:
        """Create a tag aggregation rule.

        Create one tag aggregation rule. Each metric's tags are copied from its tag configuration.
        Metrics without a tag configuration, and metrics that are not distributions or rates submitted through the Datadog Agent, are skipped and counted in the response. The request fails when every metric is skipped.

        :type body: MetricTagAggregationRuleCreateRequest
        :rtype: MetricTagAggregationRuleMutationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_tag_aggregation_rule_endpoint.call_with_http_info(**kwargs)

    def create_tag_configuration(
        self,
        metric_name: str,
        body: MetricTagConfigurationCreateRequest,
    ) -> MetricTagConfigurationResponse:
        """Create a tag configuration.

        Define queryable tag keys for an existing count, gauge, rate, distribution, or native histogram metric.
        Distribution and native histogram metrics support percentile aggregations. By setting ``exclude_tags_mode``
        to true, the behavior is changed from an allow-list to a deny-list, and tags in the defined list are
        not queryable. Can only be used with application keys of users with the ``Manage Tags for Metrics``
        permission.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :type body: MetricTagConfigurationCreateRequest
        :rtype: MetricTagConfigurationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        kwargs["body"] = body

        return self._create_tag_configuration_endpoint.call_with_http_info(**kwargs)

    def create_tag_indexing_rule(
        self,
        body: TagIndexingRuleCreateRequest,
    ) -> TagIndexingRuleResponse:
        """Create a tag indexing rule.

        Create a tag indexing rule for the org. ``rule_order`` is assigned server-side as max+1
        among existing rules; use the reorder endpoint to change the evaluation order.
        Every rule that matches a metric applies, in ``rule_order`` ; a rule with
        ``override_previous_rules`` set to ``false`` (merge) adds to the tags configured by earlier
        rules, and a rule with ``override_previous_rules`` set to ``true`` replaces them.
        Requires the ``Manage Tags for Metrics`` permission.

        Limits:

        * An org can have at most 1,000 active tag indexing rules. Creating a rule when the org
          already has 1,000 active rules returns a 403 error with the title
          ``Tag indexing rule limit reached``.
        * Tag indexing rules are unavailable for orgs with more than 700,000 custom metrics;
          requests from those orgs return a 403 error with the title ``Tag indexing rules unavailable``.
        * ``name`` can be at most 200 characters, and ``metric_name_matches`` can contain at most
          50 patterns of at most 200 characters each. Requests that exceed these limits return a
          400 error.

        :type body: TagIndexingRuleCreateRequest
        :rtype: TagIndexingRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_tag_indexing_rule_endpoint.call_with_http_info(**kwargs)

    def create_tag_indexing_rule_exemption(
        self,
        metric_name: str,
        body: TagIndexingRuleExemptionCreateRequest,
    ) -> TagIndexingRuleExemptionResponse:
        """Create a tag indexing rule exemption.

        Exempt a metric from all tag indexing rules. The response includes the created
        exemption resource. Requires the ``Manage Tags for Metrics`` permission.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :type body: TagIndexingRuleExemptionCreateRequest
        :rtype: TagIndexingRuleExemptionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        kwargs["body"] = body

        return self._create_tag_indexing_rule_exemption_endpoint.call_with_http_info(**kwargs)

    def delete_derived_metric(
        self,
        metric_name: str,
    ) -> None:
        """Delete a derived metric.

        Delete a derived metric by name. Idempotent: returns 204 regardless of whether the derived
        metric existed. Requires the ``Manage Tags for Metrics`` permission.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._delete_derived_metric_endpoint.call_with_http_info(**kwargs)

    def delete_historical_metrics_configuration(
        self,
        metric_name: str,
    ) -> None:
        """Delete a historical metrics configuration.

        Disable historical metrics ingestion for a metric. Idempotent: always returns 204,
        whether or not the configuration existed or the metric itself still exists, so that
        Terraform destroy succeeds for a metric removed out-of-band.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._delete_historical_metrics_configuration_endpoint.call_with_http_info(**kwargs)

    def delete_metric_percentile_aggregations(
        self,
        metric_name: str,
    ) -> None:
        """Disable percentile aggregations.

        Disable percentile aggregations for one metric without deleting the metric or its tag
        configuration. Existing tag keys, allow-list or deny-list mode, and tag indexing rule
        ownership are preserved. A tag configuration is not required or created.

        Returns ``204 No Content`` with an empty response body when disabling succeeds, when
        percentiles are already disabled, when the metric or its distribution aggregation
        configuration is missing or deleted, or when the metric is no longer a distribution metric.
        Unlike PUT with ``enabled: false`` , DELETE treats a non-distribution metric as a successful
        no-op. Derived and other ineligible distribution metrics are still rejected with ``400 Bad Request`` ;
        other failures are not treated as successful cleanup.

        Subsequent GET requests are eventually consistent and can temporarily contain the previous setting.
        Errors use an ``errors`` array of strings.
        Requires either the ``metric_percentiles_write`` or ``metric_tags_write`` permission.
        Grant ``metric_percentiles_write`` alone for least-privilege percentile management
        without metric tag write access.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._delete_metric_percentile_aggregations_endpoint.call_with_http_info(**kwargs)

    def delete_tag_aggregation_rule(
        self,
        id: str,
    ) -> None:
        """Delete a tag aggregation rule.

        Delete one tag aggregation rule.

        :param id: Tag aggregation rule ID.
        :type id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._delete_tag_aggregation_rule_endpoint.call_with_http_info(**kwargs)

    def delete_tag_configuration(
        self,
        metric_name: str,
    ) -> None:
        """Delete a tag configuration.

        Deletes a metric's tag configuration. Can only be used with application
        keys from users with the ``Manage Tags for Metrics`` permission.
        Note: This operation is irreversible.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._delete_tag_configuration_endpoint.call_with_http_info(**kwargs)

    def delete_tag_indexing_rule(
        self,
        id: str,
    ) -> None:
        """Delete a tag indexing rule.

        Soft-delete a tag indexing rule. Idempotent: returns 204 whether the rule existed or was already deleted.
        Remaining rules in the org are automatically re-sequenced to keep ``rule_order`` dense and 1-based.
        Requires the ``Manage Tags for Metrics`` permission.

        :param id: ID of the tag indexing rule.
        :type id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._delete_tag_indexing_rule_endpoint.call_with_http_info(**kwargs)

    def delete_tag_indexing_rule_exemption(
        self,
        metric_name: str,
    ) -> None:
        """Delete a tag indexing rule exemption.

        Remove a metric's exemption from tag indexing rules. Idempotent: returns 204 whether or not
        an exemption existed. Any associated legacy tag configuration record is also removed.
        Requires the ``Manage Tags for Metrics`` permission.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._delete_tag_indexing_rule_exemption_endpoint.call_with_http_info(**kwargs)

    def estimate_metrics_output_series(
        self,
        metric_name: str,
        *,
        filter_groups: Union[str, UnsetType] = unset,
        filter_exclude_tags_mode: Union[bool, UnsetType] = unset,
        filter_hours_ago: Union[int, UnsetType] = unset,
        filter_num_aggregations: Union[int, UnsetType] = unset,
        filter_pct: Union[bool, UnsetType] = unset,
        filter_timespan_h: Union[int, UnsetType] = unset,
    ) -> MetricEstimateResponse:
        """Tag Configuration Cardinality Estimator.

        Returns the estimated cardinality for a metric with a given tag, percentile and number of aggregations
        configuration using Metrics without Limits&trade;.

        To compare current volumes across many metrics, use ``GET /api/v2/metrics`` with ``include=metric_volumes``
        instead of calling this endpoint for each metric.

        A ``404 Not Found`` response means that no metric with this name exists in your organization. A
        ``400 Bad Request`` response means that a query parameter is invalid, or that the metric has no data in the
        queried window. For no data, the error message says so and names the window that was queried, which can
        differ from the requested one.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :param filter_groups: Comma-separated list of tag keys that the metric is configured to query with. For example: ``filter[groups]=app,host``.
        :type filter_groups: str, optional
        :param filter_exclude_tags_mode: When ``true`` , ``filter[groups]`` is treated as an exclude list instead of an include list. Defaults to ``false``.
        :type filter_exclude_tags_mode: bool, optional
        :param filter_hours_ago: The number of hours of look back (from now) to estimate cardinality with.
            If unspecified, it defaults to 0 hours (the most recent data). Values below 0 return ``400 Bad Request``.
        :type filter_hours_ago: int, optional
        :param filter_num_aggregations: Deprecated. Number of aggregations has no impact on volume.
        :type filter_num_aggregations: int, optional
        :param filter_pct: Deprecated. This query parameter has no effect on the estimate.
        :type filter_pct: bool, optional
        :param filter_timespan_h: A window, in hours, from the look back to estimate cardinality with. The minimum and default is 1 hour.
            Smaller values return ``400 Bad Request``.
        :type filter_timespan_h: int, optional
        :rtype: MetricEstimateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        if filter_groups is not unset:
            kwargs["filter_groups"] = filter_groups

        if filter_exclude_tags_mode is not unset:
            kwargs["filter_exclude_tags_mode"] = filter_exclude_tags_mode

        if filter_hours_ago is not unset:
            kwargs["filter_hours_ago"] = filter_hours_ago

        if filter_num_aggregations is not unset:
            kwargs["filter_num_aggregations"] = filter_num_aggregations

        if filter_pct is not unset:
            kwargs["filter_pct"] = filter_pct

        if filter_timespan_h is not unset:
            kwargs["filter_timespan_h"] = filter_timespan_h

        return self._estimate_metrics_output_series_endpoint.call_with_http_info(**kwargs)

    def get_derived_metric(
        self,
        metric_name: str,
    ) -> DerivedMetricResponse:
        """Get a derived metric.

        Get the definition of a derived metric by name.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: DerivedMetricResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._get_derived_metric_endpoint.call_with_http_info(**kwargs)

    def get_historical_metrics_configuration(
        self,
        metric_name: str,
    ) -> HistoricalMetricsConfigurationResponse:
        """Get a historical metrics configuration.

        Get the historical metrics ingestion configuration for a metric. Existence of the
        resource means historical metrics ingestion is enabled; returns 404 when it is not
        enabled for the metric.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: HistoricalMetricsConfigurationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._get_historical_metrics_configuration_endpoint.call_with_http_info(**kwargs)

    def get_metric_percentile_aggregations(
        self,
        metric_name: str,
    ) -> MetricPercentileAggregationResponse:
        """Get percentile aggregations.

        Get the percentile aggregation setting for one distribution metric.
        A tag configuration is not required. A distribution metric with disabled percentile
        aggregations returns ``200 OK`` with ``enabled: false`` , not ``404 Not Found``.

        Returns ``404 Not Found`` if the metric or its distribution aggregation configuration is
        missing or deleted, or if the metric is no longer a distribution metric.
        Reads are eventually consistent: after a PUT or DELETE, this response can temporarily
        contain the previous setting.

        Errors use an ``errors`` array of strings.
        Requires the ``metrics_read`` permission.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: MetricPercentileAggregationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._get_metric_percentile_aggregations_endpoint.call_with_http_info(**kwargs)

    def get_metric_tag_cardinality_details(
        self,
        metric_name: str,
    ) -> MetricTagCardinalitiesResponse:
        """Get tag key cardinality details.

        Returns the cardinality details of tags for a specific metric.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: MetricTagCardinalitiesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._get_metric_tag_cardinality_details_endpoint.call_with_http_info(**kwargs)

    def get_tag_aggregation_rule(
        self,
        id: str,
        *,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        filter_search: Union[str, UnsetType] = unset,
    ) -> MetricTagAggregationRuleResponse:
        """Get a tag aggregation rule.

        Get one tag aggregation rule: a page of its metrics, with the rule in meta.

        :param id: Tag aggregation rule ID.
        :type id: str
        :param page_offset: Offset of the first metric to return.
        :type page_offset: int, optional
        :param page_limit: Maximum number of metrics to return.
        :type page_limit: int, optional
        :param filter_search: Search on the metric name. Use ``*`` as a wildcard:

            * ``foo*`` matches names that start with ``foo``.
            * ``*foo`` matches names that end with ``foo``.
            * ``foo`` or ``*foo*`` matches names that contain ``foo``.
        :type filter_search: str, optional
        :rtype: MetricTagAggregationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if filter_search is not unset:
            kwargs["filter_search"] = filter_search

        return self._get_tag_aggregation_rule_endpoint.call_with_http_info(**kwargs)

    def get_tag_indexing_rule(
        self,
        id: str,
    ) -> TagIndexingRuleResponse:
        """Get a tag indexing rule.

        Get a single tag indexing rule by its UUID.

        :param id: ID of the tag indexing rule.
        :type id: str
        :rtype: TagIndexingRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._get_tag_indexing_rule_endpoint.call_with_http_info(**kwargs)

    def get_tag_indexing_rule_exemption(
        self,
        metric_name: str,
    ) -> TagIndexingRuleExemptionResponse:
        """Get a tag indexing rule exemption.

        Returns why a metric is excluded from tag indexing rules.
        Returns 200 with ``kind=exemption`` when an explicit exemption exists, 200 with
        ``kind=legacy_tag_configuration`` when the metric has a legacy tag configuration acting as an
        implicit exclusion, or 404 when neither applies.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: TagIndexingRuleExemptionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._get_tag_indexing_rule_exemption_endpoint.call_with_http_info(**kwargs)

    def list_active_metric_configurations(
        self,
        metric_name: str,
        *,
        window_seconds: Union[int, UnsetType] = unset,
    ) -> MetricSuggestedTagsAndAggregationsResponse:
        """List active tags and aggregations.

        List tags and aggregations that are actively queried on dashboards, notebooks, monitors, the Metrics Explorer, and using the API for a given metric name.

        To find which of many metrics are queried or not queried, use ``GET /api/v2/metrics`` with ``filter[queried]``
        instead of calling this endpoint for each metric.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :param window_seconds: The number of seconds of look back (from now).
            Default value is 604,800 (1 week), and the minimum value is 14,400 (4 hours).
            Values below the minimum return ``400 Bad Request``.
        :type window_seconds: int, optional
        :rtype: MetricSuggestedTagsAndAggregationsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        if window_seconds is not unset:
            kwargs["window_seconds"] = window_seconds

        return self._list_active_metric_configurations_endpoint.call_with_http_info(**kwargs)

    def list_metric_assets(
        self,
        metric_name: str,
    ) -> MetricAssetsResponse:
        """Related Assets to a Metric.

        Returns dashboards, monitors, notebooks, and SLOs that a metric is stored in, if any.  Updated every 24 hours.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: MetricAssetsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._list_metric_assets_endpoint.call_with_http_info(**kwargs)

    def list_metric_metadata(
        self,
        filter_metric_name: str,
    ) -> MetricMetadataListResponse:
        """List metadata for multiple metrics.

        Get metadata for up to 50 metrics in one request: type, description, units, StatsD interval, percentile and
        historical metrics settings, how the metric is ingested, and the product that reports it.
        Results are returned in the order the metrics were requested. Metrics that don't exist are left out of ``data`` ,
        and no not-found entry is returned. To find missing metrics, compare the returned ``id`` values with the names you
        requested. If the service can't check which of the requested metrics belong to your organization, the whole
        request fails with a server error instead of leaving metrics out; retry the request.

        :param filter_metric_name: Comma-separated list of metric names, at most 50 distinct names of up to 350 characters each, and at most
            17,549 characters in total. Duplicate names are removed before counting, and results keep the order of each
            name's first occurrence. A name that isn't a valid metric name is treated like any other metric that doesn't
            exist: it's left out of ``data`` rather than failing the request.
        :type filter_metric_name: str
        :rtype: MetricMetadataListResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["filter_metric_name"] = filter_metric_name

        return self._list_metric_metadata_endpoint.call_with_http_info(**kwargs)

    def list_metric_tag_aggregation_estimates(
        self,
        filter_metric_name: str,
    ) -> MetricTagAggregationEstimateListResponse:
        """List metric tag aggregation estimates.

        Estimate the Ingested cardinality of metrics once Agent-side tag aggregation is applied, compared with their current Ingested cardinality.
        The Agent aggregates a metric down to its configured tags but always keeps ``host`` , so the estimate groups the metric by its configured tags and ``host``.
        A metric that can't be estimated gets a non- ``ok`` status instead of failing the request.

        :param filter_metric_name: Comma-separated list of metric names to estimate, at most 10 distinct names.
        :type filter_metric_name: str
        :rtype: MetricTagAggregationEstimateListResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["filter_metric_name"] = filter_metric_name

        return self._list_metric_tag_aggregation_estimates_endpoint.call_with_http_info(**kwargs)

    def list_tag_aggregation_rules(
        self,
    ) -> MetricTagAggregationRuleListResponse:
        """List tag aggregation rules.

        List tag aggregation rule summaries, newest updated first, then by rule name.

        :rtype: MetricTagAggregationRuleListResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_tag_aggregation_rules_endpoint.call_with_http_info(**kwargs)

    def list_tag_configuration_by_name(
        self,
        metric_name: str,
    ) -> MetricTagConfigurationResponse:
        """List tag configuration by name.

        Returns the tag configuration for the given metric name.

        A metric may exist and submit data without having a tag configuration. Both cases return ``404 Not Found`` ,
        with different messages: ``No tag configuration for <metric_name>`` when the metric exists without a tag
        configuration, and ``<metric_name> not found`` when no metric with this name exists in your organization.

        To list tag configurations for many metrics, use ``GET /api/v2/metrics`` with ``filter[configured]=true``
        instead of calling this endpoint for each metric.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: MetricTagConfigurationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._list_tag_configuration_by_name_endpoint.call_with_http_info(**kwargs)

    def list_tag_configurations(
        self,
        *,
        filter_configured: Union[bool, UnsetType] = unset,
        filter_is_configurable: Union[bool, UnsetType] = unset,
        filter_is_custom: Union[bool, UnsetType] = unset,
        filter_tags_configured: Union[str, UnsetType] = unset,
        filter_metric_type: Union[MetricTagConfigurationMetricTypeCategory, UnsetType] = unset,
        filter_include_percentiles: Union[bool, UnsetType] = unset,
        filter_queried: Union[bool, UnsetType] = unset,
        filter_queried_window_seconds: Union[int, UnsetType] = unset,
        filter_tags: Union[str, UnsetType] = unset,
        filter_related_assets: Union[bool, UnsetType] = unset,
        filter_metrics_id: Union[str, UnsetType] = unset,
        filter_historical_metrics: Union[bool, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        window_seconds: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
    ) -> MetricsAndMetricTagConfigurationsResponse:
        """List all metrics with volumes and query activity.

        Get a list of actively reporting metrics for your organization, with optional volumes, query activity,
        and tag configuration filters. When you need volumes, query activity, or tag configuration status for
        many metrics, use this endpoint instead of calling per-metric endpoints (such as
        ``GET /api/v2/metrics/{metric_name}/volumes`` or ``GET /api/v2/metrics/{metric_name}/tags`` ) in a loop,
        which is slower and quickly reaches rate limits. This endpoint does not return the tag keys or values
        that a metric was submitted with.

        Always paginate: send ``page[size]`` (up to 10000; a few hundred to a few thousand is typical) and follow
        ``meta.pagination.next_cursor`` (or ``links.next`` ) until it is null or missing. Without ``page[size]`` or ``page[cursor]`` ,
        the response is not paginated: it returns matching metrics in one response, with no pagination metadata,
        up to a limit of 250,000 metrics by default (some organizations have a different limit). Metrics beyond
        the limit are left out without any indication. Unpaginated requests in large organizations can also be
        slow or time out, and clients with response-size limits may fail or truncate the response.
        If a request with ``page[cursor]`` returns ``410 Gone`` , the cursor has expired: restart from the first page
        (send ``page[size]`` without ``page[cursor]`` ).

        * **Volumes** : ``include=metric_volumes`` adds the indexed and ingested volume of each metric. The volume is a
          fixed one-hour value and is not affected by ``window[seconds]``. Volumes are not returned inside ``data`` :
          each metric with volume data has a ``relationships.metric_volumes.data`` reference, and the volumes
          themselves are returned as ``metric_volumes`` resources in the top-level ``included`` array. To join them,
          match ``included[].id`` to the ``id`` of ``data[]`` items with type ``metrics`` ; both are the metric name.
          ``manage_tags`` items in ``data`` repeat the same ``id`` , so skip them when joining. Metrics without volume
          data, such as standard (non-custom) metrics, have no ``metric_volumes`` reference or entry.
        * **Top metrics by volume** : ``sort=-metric_volumes.indexed_volume`` together with ``include=metric_volumes``
          and ``page[size]`` (for example, ``page[size]=20`` ) returns the metrics with the highest indexed volume
          first. Sorting requires a paginated request.
        * **Volume for a family of metrics** : ``filter[metrics.id]=http.request*`` with ``include=metric_volumes``
          and ``page[size]`` returns volumes for every metric whose name starts with ``http.request`` (a value whose
          only ``*`` is at the end is case-sensitive). A value without ``*`` matches names that contain it, ignoring
          case.
        * **Unqueried metrics** : ``filter[queried]=false`` with ``filter[queried][window][seconds]`` (for example,
          ``2592000`` for 30 days) and ``page[size]`` returns metrics that were not queried in that window.
        * **Metrics without a tag configuration** : ``filter[configured]=false`` with ``page[size]`` returns custom
          metrics that have no Metrics without Limits&trade; tag configuration.
        * **Metric types** : if ``filter[metric_type]`` is omitted, metrics of all types are returned.

        Examples:

        * Top 20 metrics by indexed volume:
          ``GET /api/v2/metrics?include=metric_volumes&sort=-metric_volumes.indexed_volume&page[size]=20``
        * Metrics not queried in the last 30 days, with their volumes:
          ``GET /api/v2/metrics?filter[queried]=false&filter[queried][window][seconds]=2592000&include=metric_volumes&page[size]=1000``
        * Metrics without a tag configuration:
          ``GET /api/v2/metrics?filter[configured]=false&page[size]=1000``
        * Volumes for metrics whose name starts with ``http.request`` :
          ``GET /api/v2/metrics?filter[metrics.id]=http.request*&include=metric_volumes&page[size]=1000``

        Query parameters use bracket notation (for example, ``filter[tags]`` , ``filter[queried][window][seconds]`` ).
        Pass them as standard URL query strings, URL-encoding the brackets if your client does not handle them.
        For example: ``GET /api/v2/metrics?filter[tags]=env:prod&window[seconds]=86400&page[size]=500``.

        :param filter_configured: Only return custom metrics that have been configured ( ``true`` ) or not configured ( ``false`` ) with Metrics Without Limits.
        :type filter_configured: bool, optional
        :param filter_is_configurable: Only return metrics that are eligible ( ``true`` ) or ineligible ( ``false`` ) for configuration with Metrics Without Limits.
        :type filter_is_configurable: bool, optional
        :param filter_is_custom: Only return custom metrics ( ``true`` ) or standard metrics ( ``false`` ).
        :type filter_is_custom: bool, optional
        :param filter_tags_configured: Only return metrics that have the given tag key(s) in their Metrics Without Limits configuration (included or excluded).
        :type filter_tags_configured: str, optional
        :param filter_metric_type: Only return metrics of the given metric type. If omitted, metrics of all types are returned.
            ``distribution`` also matches OpenTelemetry histograms; use ``exponential_histogram`` or ``explicit_histogram``
            to return only one kind of OpenTelemetry histogram.
        :type filter_metric_type: MetricTagConfigurationMetricTypeCategory, optional
        :param filter_include_percentiles: Only return distribution metrics that have percentile aggregations enabled (true) or disabled (false).
        :type filter_include_percentiles: bool, optional
        :param filter_queried: Only return metrics that have been queried (true) or not queried (false) in the look back window. Set the window with ``filter[queried][window][seconds]`` ; if omitted, a default window is used.
        :type filter_queried: bool, optional
        :param filter_queried_window_seconds: The look-back window for ``filter[queried]`` , in seconds. You must also set ``filter[queried]`` , or the request returns a 400 error. The default value is 2,592,000 seconds (30 days), the maximum value is 15,552,000 seconds (180 days), and the minimum value is 0. With ``0`` , the window ends now, so ``filter[queried]=true`` returns almost no metrics and ``filter[queried]=false`` returns all metrics. For example: ``filter[queried]=true&filter[queried][window][seconds]=604800``.
        :type filter_queried_window_seconds: int, optional
        :param filter_tags: Only return metrics that were submitted with tags matching this expression. You can use AND, OR, IN, and wildcards. For example: ``filter[tags]=env IN (staging,test) AND service:web*``.
        :type filter_tags: str, optional
        :param filter_related_assets: Only return metrics that are used in at least one dashboard, monitor, notebook, or SLO.
        :type filter_related_assets: bool, optional
        :param filter_metrics_id: Only return metrics whose name matches this value.
            A value without ``*`` matches metric names that contain it, ignoring case (for example, ``http.request``
            matches ``app.HTTP.request.count`` ). A full metric name also matches longer names that contain it.
            ``*`` is a wildcard that can appear anywhere and more than once, and these patterns also ignore case:
            ``*.request.count`` matches names that end with ``.request.count`` , and ``app.*.count`` matches names that
            start with ``app.`` and end with ``.count``. The exception is a value whose only ``*`` is at the end (for
            example, ``http.request*`` ): it matches names that start with that text and is case-sensitive.
            Spaces are treated as ``*``. Only one value is accepted; repeating the parameter returns
            ``400 Bad Request``. Allowed characters are letters, digits, ``_`` , ``.`` , ``*`` , and spaces. Surrounding spaces
            are ignored, and an empty or spaces-only value is ignored. The value can be at most 200 characters (the
            longest metric name); a longer value returns ``400 Bad Request``.
        :type filter_metrics_id: str, optional
        :param filter_historical_metrics: Only return metrics that have historical metrics ingestion enabled ( ``true`` ) or not enabled ( ``false`` ).
        :type filter_historical_metrics: bool, optional
        :param include: Include related resources in the response. Set to ``metric_volumes`` to include indexed and ingested volume counts for each metric.
        :type include: str, optional
        :param sort: Sort results by metric volume. Prefix a key with ``-`` for descending order. Supported keys: ``metric_volumes.indexed_volume`` , ``metric_volumes.ingested_volume`` , ``metric_volumes.indexed_volume_delta`` , ``metric_volumes.ingested_volume_delta``. Requires a paginated request ( ``page[size]`` or ``page[cursor]`` ).
        :type sort: str, optional
        :param window_seconds: Only return metrics that have been actively reporting in this window. The default value is 3,600 seconds (1 hour), the maximum value is 5,184,000 seconds (60 days), and the minimum value is 0. With ``0`` , the API returns only metrics that reported in the last few minutes.
        :type window_seconds: int, optional
        :param page_size: Maximum number of results per page. Always send it: without ``page[size]`` or ``page[cursor]`` , the response
            is not paginated and is capped at 250,000 metrics by default, with no indication when results are left
            out. Send ``page[size]`` on the first request to opt in to pagination. On subsequent requests, send
            ``page[cursor]`` set to the value of ``meta.pagination.next_cursor`` from the previous response. To retain a
            custom page size, include ``page[size]`` on every request. The default value is 10000, the maximum value is
            10000, and the minimum value is 1.
        :type page_size: int, optional
        :param page_cursor: Cursor for pagination. Use ``page[size]`` to opt-in to pagination and get the first page; for subsequent pages, use the value from ``meta.pagination.next_cursor`` in the response. Pagination is complete when ``next_cursor`` is null.
            An expired cursor returns ``410 Gone`` ; restart from the first page without ``page[cursor]``.
        :type page_cursor: str, optional
        :rtype: MetricsAndMetricTagConfigurationsResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_configured is not unset:
            kwargs["filter_configured"] = filter_configured

        if filter_is_configurable is not unset:
            kwargs["filter_is_configurable"] = filter_is_configurable

        if filter_is_custom is not unset:
            kwargs["filter_is_custom"] = filter_is_custom

        if filter_tags_configured is not unset:
            kwargs["filter_tags_configured"] = filter_tags_configured

        if filter_metric_type is not unset:
            kwargs["filter_metric_type"] = filter_metric_type

        if filter_include_percentiles is not unset:
            kwargs["filter_include_percentiles"] = filter_include_percentiles

        if filter_queried is not unset:
            kwargs["filter_queried"] = filter_queried

        if filter_queried_window_seconds is not unset:
            kwargs["filter_queried_window_seconds"] = filter_queried_window_seconds

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_related_assets is not unset:
            kwargs["filter_related_assets"] = filter_related_assets

        if filter_metrics_id is not unset:
            kwargs["filter_metrics_id"] = filter_metrics_id

        if filter_historical_metrics is not unset:
            kwargs["filter_historical_metrics"] = filter_historical_metrics

        if include is not unset:
            kwargs["include"] = include

        if sort is not unset:
            kwargs["sort"] = sort

        if window_seconds is not unset:
            kwargs["window_seconds"] = window_seconds

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        return self._list_tag_configurations_endpoint.call_with_http_info(**kwargs)

    def list_tag_configurations_with_pagination(
        self,
        *,
        filter_configured: Union[bool, UnsetType] = unset,
        filter_is_configurable: Union[bool, UnsetType] = unset,
        filter_is_custom: Union[bool, UnsetType] = unset,
        filter_tags_configured: Union[str, UnsetType] = unset,
        filter_metric_type: Union[MetricTagConfigurationMetricTypeCategory, UnsetType] = unset,
        filter_include_percentiles: Union[bool, UnsetType] = unset,
        filter_queried: Union[bool, UnsetType] = unset,
        filter_queried_window_seconds: Union[int, UnsetType] = unset,
        filter_tags: Union[str, UnsetType] = unset,
        filter_related_assets: Union[bool, UnsetType] = unset,
        filter_metrics_id: Union[str, UnsetType] = unset,
        filter_historical_metrics: Union[bool, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        window_seconds: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
    ) -> collections.abc.Iterable[MetricsAndMetricTagConfigurations]:
        """List all metrics with volumes and query activity.

        Provide a paginated version of :meth:`list_tag_configurations`, returning all items.

        :param filter_configured: Only return custom metrics that have been configured ( ``true`` ) or not configured ( ``false`` ) with Metrics Without Limits.
        :type filter_configured: bool, optional
        :param filter_is_configurable: Only return metrics that are eligible ( ``true`` ) or ineligible ( ``false`` ) for configuration with Metrics Without Limits.
        :type filter_is_configurable: bool, optional
        :param filter_is_custom: Only return custom metrics ( ``true`` ) or standard metrics ( ``false`` ).
        :type filter_is_custom: bool, optional
        :param filter_tags_configured: Only return metrics that have the given tag key(s) in their Metrics Without Limits configuration (included or excluded).
        :type filter_tags_configured: str, optional
        :param filter_metric_type: Only return metrics of the given metric type. If omitted, metrics of all types are returned.
            ``distribution`` also matches OpenTelemetry histograms; use ``exponential_histogram`` or ``explicit_histogram``
            to return only one kind of OpenTelemetry histogram.
        :type filter_metric_type: MetricTagConfigurationMetricTypeCategory, optional
        :param filter_include_percentiles: Only return distribution metrics that have percentile aggregations enabled (true) or disabled (false).
        :type filter_include_percentiles: bool, optional
        :param filter_queried: Only return metrics that have been queried (true) or not queried (false) in the look back window. Set the window with ``filter[queried][window][seconds]`` ; if omitted, a default window is used.
        :type filter_queried: bool, optional
        :param filter_queried_window_seconds: The look-back window for ``filter[queried]`` , in seconds. You must also set ``filter[queried]`` , or the request returns a 400 error. The default value is 2,592,000 seconds (30 days), the maximum value is 15,552,000 seconds (180 days), and the minimum value is 0. With ``0`` , the window ends now, so ``filter[queried]=true`` returns almost no metrics and ``filter[queried]=false`` returns all metrics. For example: ``filter[queried]=true&filter[queried][window][seconds]=604800``.
        :type filter_queried_window_seconds: int, optional
        :param filter_tags: Only return metrics that were submitted with tags matching this expression. You can use AND, OR, IN, and wildcards. For example: ``filter[tags]=env IN (staging,test) AND service:web*``.
        :type filter_tags: str, optional
        :param filter_related_assets: Only return metrics that are used in at least one dashboard, monitor, notebook, or SLO.
        :type filter_related_assets: bool, optional
        :param filter_metrics_id: Only return metrics whose name matches this value.
            A value without ``*`` matches metric names that contain it, ignoring case (for example, ``http.request``
            matches ``app.HTTP.request.count`` ). A full metric name also matches longer names that contain it.
            ``*`` is a wildcard that can appear anywhere and more than once, and these patterns also ignore case:
            ``*.request.count`` matches names that end with ``.request.count`` , and ``app.*.count`` matches names that
            start with ``app.`` and end with ``.count``. The exception is a value whose only ``*`` is at the end (for
            example, ``http.request*`` ): it matches names that start with that text and is case-sensitive.
            Spaces are treated as ``*``. Only one value is accepted; repeating the parameter returns
            ``400 Bad Request``. Allowed characters are letters, digits, ``_`` , ``.`` , ``*`` , and spaces. Surrounding spaces
            are ignored, and an empty or spaces-only value is ignored. The value can be at most 200 characters (the
            longest metric name); a longer value returns ``400 Bad Request``.
        :type filter_metrics_id: str, optional
        :param filter_historical_metrics: Only return metrics that have historical metrics ingestion enabled ( ``true`` ) or not enabled ( ``false`` ).
        :type filter_historical_metrics: bool, optional
        :param include: Include related resources in the response. Set to ``metric_volumes`` to include indexed and ingested volume counts for each metric.
        :type include: str, optional
        :param sort: Sort results by metric volume. Prefix a key with ``-`` for descending order. Supported keys: ``metric_volumes.indexed_volume`` , ``metric_volumes.ingested_volume`` , ``metric_volumes.indexed_volume_delta`` , ``metric_volumes.ingested_volume_delta``. Requires a paginated request ( ``page[size]`` or ``page[cursor]`` ).
        :type sort: str, optional
        :param window_seconds: Only return metrics that have been actively reporting in this window. The default value is 3,600 seconds (1 hour), the maximum value is 5,184,000 seconds (60 days), and the minimum value is 0. With ``0`` , the API returns only metrics that reported in the last few minutes.
        :type window_seconds: int, optional
        :param page_size: Maximum number of results per page. Always send it: without ``page[size]`` or ``page[cursor]`` , the response
            is not paginated and is capped at 250,000 metrics by default, with no indication when results are left
            out. Send ``page[size]`` on the first request to opt in to pagination. On subsequent requests, send
            ``page[cursor]`` set to the value of ``meta.pagination.next_cursor`` from the previous response. To retain a
            custom page size, include ``page[size]`` on every request. The default value is 10000, the maximum value is
            10000, and the minimum value is 1.
        :type page_size: int, optional
        :param page_cursor: Cursor for pagination. Use ``page[size]`` to opt-in to pagination and get the first page; for subsequent pages, use the value from ``meta.pagination.next_cursor`` in the response. Pagination is complete when ``next_cursor`` is null.
            An expired cursor returns ``410 Gone`` ; restart from the first page without ``page[cursor]``.
        :type page_cursor: str, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[MetricsAndMetricTagConfigurations]
        """
        kwargs: Dict[str, Any] = {}
        if filter_configured is not unset:
            kwargs["filter_configured"] = filter_configured

        if filter_is_configurable is not unset:
            kwargs["filter_is_configurable"] = filter_is_configurable

        if filter_is_custom is not unset:
            kwargs["filter_is_custom"] = filter_is_custom

        if filter_tags_configured is not unset:
            kwargs["filter_tags_configured"] = filter_tags_configured

        if filter_metric_type is not unset:
            kwargs["filter_metric_type"] = filter_metric_type

        if filter_include_percentiles is not unset:
            kwargs["filter_include_percentiles"] = filter_include_percentiles

        if filter_queried is not unset:
            kwargs["filter_queried"] = filter_queried

        if filter_queried_window_seconds is not unset:
            kwargs["filter_queried_window_seconds"] = filter_queried_window_seconds

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_related_assets is not unset:
            kwargs["filter_related_assets"] = filter_related_assets

        if filter_metrics_id is not unset:
            kwargs["filter_metrics_id"] = filter_metrics_id

        if filter_historical_metrics is not unset:
            kwargs["filter_historical_metrics"] = filter_historical_metrics

        if include is not unset:
            kwargs["include"] = include

        if sort is not unset:
            kwargs["sort"] = sort

        if window_seconds is not unset:
            kwargs["window_seconds"] = window_seconds

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        local_page_size = get_attribute_from_path(kwargs, "page_size", 10000)
        endpoint = self._list_tag_configurations_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "page_cursor",
            "cursor_path": "meta.pagination.next_cursor",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_tag_indexing_rule_exemptions(
        self,
        *,
        filter_metric_prefix: Union[str, UnsetType] = unset,
        filter_safe: Union[bool, UnsetType] = unset,
        filter_tag_indexing_rule_id: Union[UUID, UnsetType] = unset,
        sort: Union[TagIndexingRuleExemptionSort, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
    ) -> TagIndexingRuleExemptionsResponse:
        """List tag indexing rule exemptions.

        Returns explicit exemptions and legacy tag configurations that exclude metrics from tag indexing rules.
        You can filter results by metric name prefix, whether an exemption is safe to remove, or the UUID of a matching
        tag indexing rule. You can sort results by metric name or by estimated change in indexed volume.

        :param filter_metric_prefix: Filter exemptions to metrics whose names start with this literal prefix.
            Matching is case-sensitive. Wildcard characters are treated literally.
        :type filter_metric_prefix: str, optional
        :param filter_safe: Filter exemptions by whether they are safe to remove. An exemption is considered safe when a fresh, usable
            estimate indicates that removing it would not increase indexed volume and would not drop tags used to query
            the metric in monitors, dashboards, notebooks, or SLOs. Set to ``true`` to return safe-to-remove exemptions,
            or ``false`` to return all other exemptions, including those with unavailable or stale estimates.
        :type filter_safe: bool, optional
        :param filter_tag_indexing_rule_id: Filter exemptions to metrics matched by the tag indexing rule with this UUID.
        :type filter_tag_indexing_rule_id: UUID, optional
        :param sort: Sort field. Prefix the field with ``-`` for descending order. The default is ``estimated_change_in_volume`` in ascending order, with the largest reductions (most negative values) first.
        :type sort: TagIndexingRuleExemptionSort, optional
        :param page_size: Maximum number of results per page. Defaults to 10000; accepts values from 1 to 10000. If
            ``meta.pagination.next_cursor`` is non-null, request the next page by passing that value as ``page[cursor]``.
            Continue until ``next_cursor`` is null.
        :type page_size: int, optional
        :param page_cursor: Cursor for pagination. Use ``page[size]`` to opt-in to pagination and get the first page; for subsequent pages, use the value from ``meta.pagination.next_cursor`` in the response. Pagination is complete when ``next_cursor`` is null.
        :type page_cursor: str, optional
        :rtype: TagIndexingRuleExemptionsResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_metric_prefix is not unset:
            kwargs["filter_metric_prefix"] = filter_metric_prefix

        if filter_safe is not unset:
            kwargs["filter_safe"] = filter_safe

        if filter_tag_indexing_rule_id is not unset:
            kwargs["filter_tag_indexing_rule_id"] = filter_tag_indexing_rule_id

        if sort is not unset:
            kwargs["sort"] = sort

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        return self._list_tag_indexing_rule_exemptions_endpoint.call_with_http_info(**kwargs)

    def list_tag_indexing_rule_exemptions_with_pagination(
        self,
        *,
        filter_metric_prefix: Union[str, UnsetType] = unset,
        filter_safe: Union[bool, UnsetType] = unset,
        filter_tag_indexing_rule_id: Union[UUID, UnsetType] = unset,
        sort: Union[TagIndexingRuleExemptionSort, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
    ) -> collections.abc.Iterable[TagIndexingRuleExemptionData]:
        """List tag indexing rule exemptions.

        Provide a paginated version of :meth:`list_tag_indexing_rule_exemptions`, returning all items.

        :param filter_metric_prefix: Filter exemptions to metrics whose names start with this literal prefix.
            Matching is case-sensitive. Wildcard characters are treated literally.
        :type filter_metric_prefix: str, optional
        :param filter_safe: Filter exemptions by whether they are safe to remove. An exemption is considered safe when a fresh, usable
            estimate indicates that removing it would not increase indexed volume and would not drop tags used to query
            the metric in monitors, dashboards, notebooks, or SLOs. Set to ``true`` to return safe-to-remove exemptions,
            or ``false`` to return all other exemptions, including those with unavailable or stale estimates.
        :type filter_safe: bool, optional
        :param filter_tag_indexing_rule_id: Filter exemptions to metrics matched by the tag indexing rule with this UUID.
        :type filter_tag_indexing_rule_id: UUID, optional
        :param sort: Sort field. Prefix the field with ``-`` for descending order. The default is ``estimated_change_in_volume`` in ascending order, with the largest reductions (most negative values) first.
        :type sort: TagIndexingRuleExemptionSort, optional
        :param page_size: Maximum number of results per page. Defaults to 10000; accepts values from 1 to 10000. If
            ``meta.pagination.next_cursor`` is non-null, request the next page by passing that value as ``page[cursor]``.
            Continue until ``next_cursor`` is null.
        :type page_size: int, optional
        :param page_cursor: Cursor for pagination. Use ``page[size]`` to opt-in to pagination and get the first page; for subsequent pages, use the value from ``meta.pagination.next_cursor`` in the response. Pagination is complete when ``next_cursor`` is null.
        :type page_cursor: str, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[TagIndexingRuleExemptionData]
        """
        kwargs: Dict[str, Any] = {}
        if filter_metric_prefix is not unset:
            kwargs["filter_metric_prefix"] = filter_metric_prefix

        if filter_safe is not unset:
            kwargs["filter_safe"] = filter_safe

        if filter_tag_indexing_rule_id is not unset:
            kwargs["filter_tag_indexing_rule_id"] = filter_tag_indexing_rule_id

        if sort is not unset:
            kwargs["sort"] = sort

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        local_page_size = get_attribute_from_path(kwargs, "page_size", 10000)
        endpoint = self._list_tag_indexing_rule_exemptions_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "page_cursor",
            "cursor_path": "meta.pagination.next_cursor",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_tag_indexing_rules(
        self,
        *,
        page_limit: Union[int, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
        search: Union[str, UnsetType] = unset,
    ) -> TagIndexingRulesResponse:
        """List tag indexing rules.

        List tag indexing rules for an org, sorted by ``rule_order`` , with offset/limit pagination.

        :param page_limit: Page size (1–1000, default 100).
        :type page_limit: int, optional
        :param page_offset: Page offset from the start of the list (default 0).
        :type page_offset: int, optional
        :param search: Substring filter on rule name.
        :type search: str, optional
        :rtype: TagIndexingRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if search is not unset:
            kwargs["search"] = search

        return self._list_tag_indexing_rules_endpoint.call_with_http_info(**kwargs)

    def list_tag_indexing_rules_for_metric(
        self,
        metric_name: str,
    ) -> TagIndexingRulesResponse:
        """List tag indexing rules for a metric.

        List the tag indexing rules that apply to a given metric, sorted by ``rule_order``.
        Matching is performed server-side using each rule's ``metric_name_matches`` glob patterns.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :rtype: TagIndexingRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        return self._list_tag_indexing_rules_for_metric_endpoint.call_with_http_info(**kwargs)

    def list_tags_by_metric_name(
        self,
        metric_name: str,
        *,
        window_seconds: Union[int, UnsetType] = unset,
        filter_tags: Union[str, UnsetType] = unset,
        filter_match: Union[str, UnsetType] = unset,
        filter_include_tag_values: Union[bool, UnsetType] = unset,
        filter_allow_partial: Union[bool, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> MetricAllTagsResponse:
        """List tags by metric name.

        View indexed and ingested tags for a given metric name.
        Results are filtered by the ``window[seconds]`` parameter, which defaults to 14400 (4 hours).
        This window only limits which tags are returned; it does not affect whether the metric is found.

        A ``404 Not Found`` response means that no metric with this exact name exists in your organization.
        Metric names must match exactly. Distribution metrics do not have suffixes such as ``.avg`` or ``.count`` ,
        so use the base metric name.

        For high-cardinality metrics, keep responses small with ``filter[include_tag_values]=false`` ,
        ``page[limit]`` , and ``filter[match]``.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :param window_seconds: The number of seconds of look back (from now) to query for tag data.
            Default value is 14400 (4 hours), minimum value is 14400 (4 hours).
            If you send a value below 14400, the request still succeeds, but the API uses 14400 (4 hours) instead
            of your value.
        :type window_seconds: int, optional
        :param filter_tags: Filter results to tags from data points that have the specified tags.
            For example, ``filter[tags]=env:staging,host:123`` returns tags only from data points with both ``env:staging`` and ``host:123``.
        :type filter_tags: str, optional
        :param filter_match: Filter returned tags to those matching a substring.
            For example, ``filter[match]=env`` returns tags like ``env:prod`` , ``environment:staging`` , etc.
        :type filter_match: str, optional
        :param filter_include_tag_values: Whether to include tag values in the response.
            Defaults to true.
        :type filter_include_tag_values: bool, optional
        :param filter_allow_partial: Whether to allow partial results.
            Defaults to false.
        :type filter_allow_partial: bool, optional
        :param page_limit: Maximum number of results to return.
        :type page_limit: int, optional
        :rtype: MetricAllTagsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        if window_seconds is not unset:
            kwargs["window_seconds"] = window_seconds

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_match is not unset:
            kwargs["filter_match"] = filter_match

        if filter_include_tag_values is not unset:
            kwargs["filter_include_tag_values"] = filter_include_tag_values

        if filter_allow_partial is not unset:
            kwargs["filter_allow_partial"] = filter_allow_partial

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        return self._list_tags_by_metric_name_endpoint.call_with_http_info(**kwargs)

    def list_volumes_by_metric_name(
        self,
        metric_name: str,
        *,
        window_seconds: Union[int, UnsetType] = unset,
    ) -> MetricVolumesResponse:
        """List distinct metric volumes by metric name.

        View hourly average cardinality for the given metric name over the look back period.
        For Metric Name Pricing customers, view total point volume for the given metric name
        over the look back period.

        To get the last hour's indexed and ingested volumes for many metrics, use ``GET /api/v2/metrics`` with
        ``include=metric_volumes`` instead of calling this endpoint for each metric. Use this endpoint when you need
        a longer look-back for a single metric.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :param window_seconds: The number of seconds of look back (from now).
            Default value is 3,600 (1 hour), maximum value is 2,592,000 (1 month).
        :type window_seconds: int, optional
        :rtype: MetricVolumesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        if window_seconds is not unset:
            kwargs["window_seconds"] = window_seconds

        return self._list_volumes_by_metric_name_endpoint.call_with_http_info(**kwargs)

    def query_scalar_data(
        self,
        body: ScalarFormulaQueryRequest,
    ) -> ScalarFormulaQueryResponse:
        """Query scalar data across multiple products.

        Query scalar values (as seen on Query Value, Table, and Toplist widgets).
        Multiple data sources are supported with the ability to
        process the data using formulas and functions.

        :type body: ScalarFormulaQueryRequest
        :rtype: ScalarFormulaQueryResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._query_scalar_data_endpoint.call_with_http_info(**kwargs)

    def query_timeseries_data(
        self,
        body: TimeseriesFormulaQueryRequest,
    ) -> TimeseriesFormulaQueryResponse:
        """Query timeseries data across multiple products.

        Query timeseries data across various data sources and
        process the data by applying formulas and functions. Datadog recommends
        using this endpoint over the v1 ``/api/v1/query`` endpoint for querying
        timeseries data.

        :type body: TimeseriesFormulaQueryRequest
        :rtype: TimeseriesFormulaQueryResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._query_timeseries_data_endpoint.call_with_http_info(**kwargs)

    def reorder_tag_indexing_rules(
        self,
        body: TagIndexingRuleOrderRequest,
    ) -> None:
        """Reorder tag indexing rules.

        Atomically re-sequence the tag indexing rules for an org to match the supplied list of rule UUIDs.
        The server assigns ``rule_order`` 1, 2, … matching each rule UUID by position in the list.
        The UUIDs of all active rules (at most 1,000) must be provided; omitting any active rule UUID
        returns a 400 error.
        Requires the ``Manage Tags for Metrics`` permission.

        :type body: TagIndexingRuleOrderRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_tag_indexing_rules_endpoint.call_with_http_info(**kwargs)

    def submit_metrics(
        self,
        body: MetricPayload,
        *,
        content_encoding: Union[MetricContentEncoding, UnsetType] = unset,
    ) -> IntakePayloadAccepted:
        """Submit metrics.

        The metrics end-point allows you to post time-series data that can be graphed on Datadog’s dashboards.
        The maximum payload size is 500 kilobytes (512000 bytes). Compressed payloads must have a decompressed size of less than 5 megabytes (5242880 bytes).

        If you’re submitting metrics directly to the Datadog API without using DogStatsD, expect:

        * 64 bits for the timestamp
        * 64 bits for the value
        * 20 bytes for the metric names
        * 50 bytes for the timeseries
        * The full payload is approximately 100 bytes.

        Host name is one of the resources in the Resources field.

        :type body: MetricPayload
        :param content_encoding: HTTP header used to compress the media-type.
        :type content_encoding: MetricContentEncoding, optional
        :rtype: IntakePayloadAccepted
        """
        kwargs: Dict[str, Any] = {}
        if content_encoding is not unset:
            kwargs["content_encoding"] = content_encoding

        kwargs["body"] = body

        return self._submit_metrics_endpoint.call_with_http_info(**kwargs)

    def update_derived_metric(
        self,
        metric_name: str,
        body: DerivedMetricCreateRequest,
    ) -> DerivedMetricResponse:
        """Update a derived metric.

        Update the definition of an existing derived metric. The ``id`` in the request body
        must match the ``metric_name`` path parameter. Requires the ``Manage Tags for Metrics`` permission.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :type body: DerivedMetricCreateRequest
        :rtype: DerivedMetricResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        kwargs["body"] = body

        return self._update_derived_metric_endpoint.call_with_http_info(**kwargs)

    def update_metric_percentile_aggregations(
        self,
        metric_name: str,
        body: MetricPercentileAggregationRequest,
    ) -> MetricPercentileAggregationResponse:
        """Update percentile aggregations.

        Enable or disable percentile aggregations for one existing distribution metric.
        Set the required ``enabled`` attribute to ``true`` to enable them or ``false`` to disable them.
        A tag configuration is not required or created. Existing tag keys, allow-list or deny-list
        mode, and tag indexing rule ownership are preserved.

        Standard and integration distribution metrics are supported. Non-distribution metrics,
        derived metrics, and other metrics ineligible for percentile configuration are rejected
        with ``400 Bad Request``.
        A missing metric or distribution aggregation configuration returns ``404 Not Found``.
        These checks also apply when ``enabled`` is ``false`` ; use DELETE for idempotent cleanup.

        A successful response contains the committed setting. Subsequent GET requests are
        eventually consistent and can temporarily contain the previous setting.
        Errors use an ``errors`` array of strings.
        Requires either the ``metric_percentiles_write`` or ``metric_tags_write`` permission.
        Grant ``metric_percentiles_write`` alone for least-privilege percentile management
        without metric tag write access.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :type body: MetricPercentileAggregationRequest
        :rtype: MetricPercentileAggregationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        kwargs["body"] = body

        return self._update_metric_percentile_aggregations_endpoint.call_with_http_info(**kwargs)

    def update_tag_aggregation_rule(
        self,
        id: str,
        body: MetricTagAggregationRuleUpdateRequest,
    ) -> MetricTagAggregationRuleMutationResponse:
        """Update a tag aggregation rule.

        Rename a tag aggregation rule, or add or remove its metrics.
        Each added metric's tags are copied from its tag configuration. Metrics that can't be added are skipped
        and counted in the response, as on create.

        :param id: Tag aggregation rule ID.
        :type id: str
        :type body: MetricTagAggregationRuleUpdateRequest
        :rtype: MetricTagAggregationRuleMutationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        kwargs["body"] = body

        return self._update_tag_aggregation_rule_endpoint.call_with_http_info(**kwargs)

    def update_tag_configuration(
        self,
        metric_name: str,
        body: MetricTagConfigurationUpdateRequest,
    ) -> MetricTagConfigurationResponse:
        """Update a tag configuration.

        Update the tag configuration of a metric, percentile aggregations of a distribution or native histogram metric,
        or custom aggregations of a count, rate, or gauge metric. By setting ``exclude_tags_mode`` to true, the behavior changes
        from an allow-list to a deny-list, and tags in the defined list will not be queryable.
        Can only be used with application keys from users with the ``Manage Tags for Metrics`` permission. This endpoint requires
        a tag configuration to be created first.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :type body: MetricTagConfigurationUpdateRequest
        :rtype: MetricTagConfigurationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        kwargs["body"] = body

        return self._update_tag_configuration_endpoint.call_with_http_info(**kwargs)

    def update_tag_indexing_rule(
        self,
        id: str,
        body: TagIndexingRuleUpdateRequest,
    ) -> TagIndexingRuleResponse:
        """Update a tag indexing rule.

        Partially update a tag indexing rule. Fields omitted from the request body are left unchanged.
        Setting ``rule_order`` to a value already used by another rule returns 409; use the
        reorder endpoint for atomic re-sequencing. ``name`` can be at most 200 characters, and
        ``metric_name_matches`` can contain at most 50 patterns of at most 200 characters each;
        requests that exceed these limits return a 400 error.
        Requires the ``Manage Tags for Metrics`` permission.

        :param id: ID of the tag indexing rule.
        :type id: str
        :type body: TagIndexingRuleUpdateRequest
        :rtype: TagIndexingRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        kwargs["body"] = body

        return self._update_tag_indexing_rule_endpoint.call_with_http_info(**kwargs)

    def update_tag_indexing_rule_exemption(
        self,
        metric_name: str,
        body: TagIndexingRuleExemptionUpdateRequest,
    ) -> TagIndexingRuleExemptionResponse:
        """Update a tag indexing rule exemption.

        Update the reason for an explicit tag indexing rule exemption. The exemption's ``created_at`` and
        ``created_by_handle`` values remain unchanged. Returns 404 when the metric has no explicit exemption or has
        only a legacy tag configuration. Requires the ``Manage Tags for Metrics`` permission.

        :param metric_name: The name of the metric.
        :type metric_name: str
        :type body: TagIndexingRuleExemptionUpdateRequest
        :rtype: TagIndexingRuleExemptionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["metric_name"] = metric_name

        kwargs["body"] = body

        return self._update_tag_indexing_rule_exemption_endpoint.call_with_http_info(**kwargs)
