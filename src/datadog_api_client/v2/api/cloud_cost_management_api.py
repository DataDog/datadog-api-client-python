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
    set_attribute_from_path,
    get_attribute_from_path,
    UnsetType,
    unset,
    UUID,
)
from datadog_api_client.v2.model.account_filters_response import AccountFiltersResponse
from datadog_api_client.v2.model.account_filters_patch_request import AccountFiltersPatchRequest
from datadog_api_client.v2.model.cost_anomalies_response import CostAnomaliesResponse
from datadog_api_client.v2.model.cost_anomaly_response import CostAnomalyResponse
from datadog_api_client.v2.model.arbitrary_rule_response_array import ArbitraryRuleResponseArray
from datadog_api_client.v2.model.arbitrary_rule_response import ArbitraryRuleResponse
from datadog_api_client.v2.model.arbitrary_cost_upsert_request import ArbitraryCostUpsertRequest
from datadog_api_client.v2.model.reorder_rule_resource_array import ReorderRuleResourceArray
from datadog_api_client.v2.model.arbitrary_rule_status_response_array import ArbitraryRuleStatusResponseArray
from datadog_api_client.v2.model.aws_cur_configs_response import AwsCURConfigsResponse
from datadog_api_client.v2.model.aws_cur_config_response import AwsCurConfigResponse
from datadog_api_client.v2.model.aws_cur_config_post_request import AwsCURConfigPostRequest
from datadog_api_client.v2.model.aws_cur_config_patch_request import AwsCURConfigPatchRequest
from datadog_api_client.v2.model.azure_uc_configs_response import AzureUCConfigsResponse
from datadog_api_client.v2.model.azure_uc_config_pairs_response import AzureUCConfigPairsResponse
from datadog_api_client.v2.model.azure_uc_config_post_request import AzureUCConfigPostRequest
from datadog_api_client.v2.model.uc_config_pair import UCConfigPair
from datadog_api_client.v2.model.azure_uc_config_patch_request import AzureUCConfigPatchRequest
from datadog_api_client.v2.model.budget_with_entries import BudgetWithEntries
from datadog_api_client.v2.model.validation_response import ValidationResponse
from datadog_api_client.v2.model.custom_forecast_response import CustomForecastResponse
from datadog_api_client.v2.model.custom_forecast_upsert_request import CustomForecastUpsertRequest
from datadog_api_client.v2.model.budget_validation_response import BudgetValidationResponse
from datadog_api_client.v2.model.budget_validation_request import BudgetValidationRequest
from datadog_api_client.v2.model.budget_array import BudgetArray
from datadog_api_client.v2.model.cloud_cost_accounts_response import CloudCostAccountsResponse
from datadog_api_client.v2.model.commitments_list_response import CommitmentsListResponse
from datadog_api_client.v2.model.commitments_provider import CommitmentsProvider
from datadog_api_client.v2.model.commitments_product_scope import CommitmentsProductScope
from datadog_api_client.v2.model.commitments_commitment_type import CommitmentsCommitmentType
from datadog_api_client.v2.model.commitments_coverage_scalar_response import CommitmentsCoverageScalarResponse
from datadog_api_client.v2.model.commitments_coverage_timeseries_response import CommitmentsCoverageTimeseriesResponse
from datadog_api_client.v2.model.commitments_on_demand_hotspots_scalar_response import (
    CommitmentsOnDemandHotspotsScalarResponse,
)
from datadog_api_client.v2.model.commitments_savings_scalar_response import CommitmentsSavingsScalarResponse
from datadog_api_client.v2.model.commitments_savings_timeseries_response import CommitmentsSavingsTimeseriesResponse
from datadog_api_client.v2.model.commitments_utilization_scalar_response import CommitmentsUtilizationScalarResponse
from datadog_api_client.v2.model.commitments_utilization_timeseries_response import (
    CommitmentsUtilizationTimeseriesResponse,
)
from datadog_api_client.v2.model.custom_costs_file_list_response import CustomCostsFileListResponse
from datadog_api_client.v2.model.custom_costs_file_upload_response import CustomCostsFileUploadResponse
from datadog_api_client.v2.model.custom_costs_file_line_item import CustomCostsFileLineItem
from datadog_api_client.v2.model.custom_costs_file_get_response import CustomCostsFileGetResponse
from datadog_api_client.v2.model.custom_costs_file_update_request import CustomCostsFileUpdateRequest
from datadog_api_client.v2.model.gcp_usage_cost_configs_response import GCPUsageCostConfigsResponse
from datadog_api_client.v2.model.gcp_usage_cost_config_response import GCPUsageCostConfigResponse
from datadog_api_client.v2.model.gcp_usage_cost_config_post_request import GCPUsageCostConfigPostRequest
from datadog_api_client.v2.model.gcp_uc_config_response import GcpUcConfigResponse
from datadog_api_client.v2.model.gcp_usage_cost_config_patch_request import GCPUsageCostConfigPatchRequest
from datadog_api_client.v2.model.oci_configs_response import OCIConfigsResponse
from datadog_api_client.v2.model.cost_recommendation_array import CostRecommendationArray
from datadog_api_client.v2.model.recommendations_filter_request import RecommendationsFilterRequest
from datadog_api_client.v2.model.cost_recommendation_data import CostRecommendationData
from datadog_api_client.v2.model.recommendations_aggregate_response import RecommendationsAggregateResponse
from datadog_api_client.v2.model.recommendations_aggregate_request import RecommendationsAggregateRequest
from datadog_api_client.v2.model.cost_tag_descriptions_response import CostTagDescriptionsResponse
from datadog_api_client.v2.model.cost_tag_description_response import CostTagDescriptionResponse
from datadog_api_client.v2.model.cost_tag_description_upsert_request import CostTagDescriptionUpsertRequest
from datadog_api_client.v2.model.generate_cost_tag_description_response import GenerateCostTagDescriptionResponse
from datadog_api_client.v2.model.cost_tag_keys_response import CostTagKeysResponse
from datadog_api_client.v2.model.cost_tag_key_response import CostTagKeyResponse
from datadog_api_client.v2.model.cost_tag_key_metadata_response import CostTagKeyMetadataResponse
from datadog_api_client.v2.model.cost_tag_metadata_daily_filter import CostTagMetadataDailyFilter
from datadog_api_client.v2.model.cost_currency_response import CostCurrencyResponse
from datadog_api_client.v2.model.cost_metrics_response import CostMetricsResponse
from datadog_api_client.v2.model.cost_tag_metadata_months_response import CostTagMetadataMonthsResponse
from datadog_api_client.v2.model.cost_orchestrators_response import CostOrchestratorsResponse
from datadog_api_client.v2.model.cost_tag_key_sources_response import CostTagKeySourcesResponse
from datadog_api_client.v2.model.cost_tags_response import CostTagsResponse
from datadog_api_client.v2.model.unit_costs_response import UnitCostsResponse
from datadog_api_client.v2.model.unit_cost_response import UnitCostResponse
from datadog_api_client.v2.model.unit_cost_create_request import UnitCostCreateRequest
from datadog_api_client.v2.model.unit_cost_update_request import UnitCostUpdateRequest
from datadog_api_client.v2.model.ruleset_resp_array import RulesetRespArray
from datadog_api_client.v2.model.ruleset_resp import RulesetResp
from datadog_api_client.v2.model.create_ruleset_request import CreateRulesetRequest
from datadog_api_client.v2.model.reorder_ruleset_resource_array import ReorderRulesetResourceArray
from datadog_api_client.v2.model.ruleset_status_resp_array import RulesetStatusRespArray
from datadog_api_client.v2.model.rules_validate_query_response import RulesValidateQueryResponse
from datadog_api_client.v2.model.rules_validate_query_request import RulesValidateQueryRequest
from datadog_api_client.v2.model.update_ruleset_request import UpdateRulesetRequest


class CloudCostManagementApi:
    """
    The Cloud Cost Management API allows you to set up, edit, and delete Cloud Cost Management accounts for AWS, Azure, and Google Cloud. You can query your cost data by using the `Metrics endpoint <https://docs.datadoghq.com/api/latest/metrics/#query-timeseries-data-across-multiple-products>`_ and the ``cloud_cost`` data source. For more information, see the `Cloud Cost Management documentation <https://docs.datadoghq.com/cloud_cost_management/>`_.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._aggregate_cost_recommendations_endpoint = _Endpoint(
            settings={
                "response_type": (RecommendationsAggregateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/recommendations/aggregate",
                "operation_id": "aggregate_cost_recommendations",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (RecommendationsAggregateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_cost_awscur_config_endpoint = _Endpoint(
            settings={
                "response_type": (AwsCurConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/aws_cur_config",
                "operation_id": "create_cost_awscur_config",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AwsCURConfigPostRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_cost_azure_uc_configs_endpoint = _Endpoint(
            settings={
                "response_type": (AzureUCConfigPairsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/azure_uc_config",
                "operation_id": "create_cost_azure_uc_configs",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AzureUCConfigPostRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_cost_gcp_usage_cost_config_endpoint = _Endpoint(
            settings={
                "response_type": (GCPUsageCostConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/gcp_uc_config",
                "operation_id": "create_cost_gcp_usage_cost_config",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (GCPUsageCostConfigPostRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_custom_allocation_rule_endpoint = _Endpoint(
            settings={
                "response_type": (ArbitraryRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/arbitrary_rule",
                "operation_id": "create_custom_allocation_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ArbitraryCostUpsertRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_tag_pipelines_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": (RulesetResp,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/tags/enrichment",
                "operation_id": "create_tag_pipelines_ruleset",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateRulesetRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_unit_cost_endpoint = _Endpoint(
            settings={
                "response_type": (UnitCostResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/unit_costs",
                "operation_id": "create_unit_cost",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (UnitCostCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_budget_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/budget/{budget_id}",
                "operation_id": "delete_budget",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "budget_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "budget_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_cost_awscur_config_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/aws_cur_config/{cloud_account_id}",
                "operation_id": "delete_cost_awscur_config",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "cloud_account_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "cloud_account_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_cost_azure_uc_config_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/azure_uc_config/{cloud_account_id}",
                "operation_id": "delete_cost_azure_uc_config",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "cloud_account_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "cloud_account_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_cost_gcp_usage_cost_config_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/gcp_uc_config/{cloud_account_id}",
                "operation_id": "delete_cost_gcp_usage_cost_config",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "cloud_account_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "cloud_account_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_cost_tag_description_by_key_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_descriptions/{tag_key}",
                "operation_id": "delete_cost_tag_description_by_key",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "tag_key": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "tag_key",
                    "location": "path",
                },
                "cloud": {
                    "openapi_types": (str,),
                    "attribute": "cloud",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_custom_allocation_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/arbitrary_rule/{rule_id}",
                "operation_id": "delete_custom_allocation_rule",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_custom_costs_file_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/custom_costs/{file_id}",
                "operation_id": "delete_custom_costs_file",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "file_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "file_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_custom_forecast_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/budget/{budget_id}/custom-forecast",
                "operation_id": "delete_custom_forecast",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "budget_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "budget_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_tag_pipelines_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/tags/enrichment/{ruleset_id}",
                "operation_id": "delete_tag_pipelines_ruleset",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "ruleset_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_unit_cost_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/unit_costs/{unit_cost_id}",
                "operation_id": "delete_unit_cost",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "unit_cost_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "unit_cost_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._generate_cost_tag_description_by_key_endpoint = _Endpoint(
            settings={
                "response_type": (GenerateCostTagDescriptionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_descriptions/{tag_key}/generate",
                "operation_id": "generate_cost_tag_description_by_key",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "tag_key": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "tag_key",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_budget_endpoint = _Endpoint(
            settings={
                "response_type": (BudgetWithEntries,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/budget/{budget_id}",
                "operation_id": "get_budget",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "budget_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "budget_id",
                    "location": "path",
                },
                "actual": {
                    "openapi_types": (bool,),
                    "attribute": "actual",
                    "location": "query",
                },
                "forecast": {
                    "openapi_types": (bool,),
                    "attribute": "forecast",
                    "location": "query",
                },
                "start": {
                    "openapi_types": (int,),
                    "attribute": "start",
                    "location": "query",
                },
                "end": {
                    "openapi_types": (int,),
                    "attribute": "end",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_commitments_commitment_list_endpoint = _Endpoint(
            settings={
                "response_type": (CommitmentsListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/commitments/commitment-list",
                "operation_id": "get_commitments_commitment_list",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "provider": {
                    "required": True,
                    "openapi_types": (CommitmentsProvider,),
                    "attribute": "provider",
                    "location": "query",
                },
                "product": {
                    "openapi_types": (str,),
                    "attribute": "product",
                    "location": "query",
                },
                "product_scope": {
                    "openapi_types": (CommitmentsProductScope,),
                    "attribute": "productScope",
                    "location": "query",
                },
                "start": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "start",
                    "location": "query",
                },
                "end": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "end",
                    "location": "query",
                },
                "filter_by": {
                    "openapi_types": (str,),
                    "attribute": "filterBy",
                    "location": "query",
                },
                "commitment_type": {
                    "openapi_types": (CommitmentsCommitmentType,),
                    "attribute": "commitmentType",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_commitments_coverage_scalar_endpoint = _Endpoint(
            settings={
                "response_type": (CommitmentsCoverageScalarResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/commitments/coverage/scalar",
                "operation_id": "get_commitments_coverage_scalar",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "provider": {
                    "required": True,
                    "openapi_types": (CommitmentsProvider,),
                    "attribute": "provider",
                    "location": "query",
                },
                "product": {
                    "openapi_types": (str,),
                    "attribute": "product",
                    "location": "query",
                },
                "product_scope": {
                    "openapi_types": (CommitmentsProductScope,),
                    "attribute": "productScope",
                    "location": "query",
                },
                "start": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "start",
                    "location": "query",
                },
                "end": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "end",
                    "location": "query",
                },
                "filter_by": {
                    "openapi_types": (str,),
                    "attribute": "filterBy",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_commitments_coverage_timeseries_endpoint = _Endpoint(
            settings={
                "response_type": (CommitmentsCoverageTimeseriesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/commitments/coverage/timeseries",
                "operation_id": "get_commitments_coverage_timeseries",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "provider": {
                    "required": True,
                    "openapi_types": (CommitmentsProvider,),
                    "attribute": "provider",
                    "location": "query",
                },
                "product": {
                    "openapi_types": (str,),
                    "attribute": "product",
                    "location": "query",
                },
                "product_scope": {
                    "openapi_types": (CommitmentsProductScope,),
                    "attribute": "productScope",
                    "location": "query",
                },
                "start": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "start",
                    "location": "query",
                },
                "end": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "end",
                    "location": "query",
                },
                "filter_by": {
                    "openapi_types": (str,),
                    "attribute": "filterBy",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_commitments_on_demand_hotspots_scalar_endpoint = _Endpoint(
            settings={
                "response_type": (CommitmentsOnDemandHotspotsScalarResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/commitments/on-demand-hot-spots/scalar",
                "operation_id": "get_commitments_on_demand_hotspots_scalar",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "provider": {
                    "required": True,
                    "openapi_types": (CommitmentsProvider,),
                    "attribute": "provider",
                    "location": "query",
                },
                "product": {
                    "openapi_types": (str,),
                    "attribute": "product",
                    "location": "query",
                },
                "product_scope": {
                    "openapi_types": (CommitmentsProductScope,),
                    "attribute": "productScope",
                    "location": "query",
                },
                "start": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "start",
                    "location": "query",
                },
                "end": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "end",
                    "location": "query",
                },
                "filter_by": {
                    "openapi_types": (str,),
                    "attribute": "filterBy",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_commitments_savings_scalar_endpoint = _Endpoint(
            settings={
                "response_type": (CommitmentsSavingsScalarResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/commitments/savings/scalar",
                "operation_id": "get_commitments_savings_scalar",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "provider": {
                    "required": True,
                    "openapi_types": (CommitmentsProvider,),
                    "attribute": "provider",
                    "location": "query",
                },
                "product": {
                    "openapi_types": (str,),
                    "attribute": "product",
                    "location": "query",
                },
                "product_scope": {
                    "openapi_types": (CommitmentsProductScope,),
                    "attribute": "productScope",
                    "location": "query",
                },
                "start": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "start",
                    "location": "query",
                },
                "end": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "end",
                    "location": "query",
                },
                "filter_by": {
                    "openapi_types": (str,),
                    "attribute": "filterBy",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_commitments_savings_timeseries_endpoint = _Endpoint(
            settings={
                "response_type": (CommitmentsSavingsTimeseriesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/commitments/savings/timeseries",
                "operation_id": "get_commitments_savings_timeseries",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "provider": {
                    "required": True,
                    "openapi_types": (CommitmentsProvider,),
                    "attribute": "provider",
                    "location": "query",
                },
                "product": {
                    "openapi_types": (str,),
                    "attribute": "product",
                    "location": "query",
                },
                "product_scope": {
                    "openapi_types": (CommitmentsProductScope,),
                    "attribute": "productScope",
                    "location": "query",
                },
                "start": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "start",
                    "location": "query",
                },
                "end": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "end",
                    "location": "query",
                },
                "filter_by": {
                    "openapi_types": (str,),
                    "attribute": "filterBy",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_commitments_utilization_scalar_endpoint = _Endpoint(
            settings={
                "response_type": (CommitmentsUtilizationScalarResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/commitments/utilization/scalar",
                "operation_id": "get_commitments_utilization_scalar",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "provider": {
                    "required": True,
                    "openapi_types": (CommitmentsProvider,),
                    "attribute": "provider",
                    "location": "query",
                },
                "product": {
                    "openapi_types": (str,),
                    "attribute": "product",
                    "location": "query",
                },
                "product_scope": {
                    "openapi_types": (CommitmentsProductScope,),
                    "attribute": "productScope",
                    "location": "query",
                },
                "start": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "start",
                    "location": "query",
                },
                "end": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "end",
                    "location": "query",
                },
                "filter_by": {
                    "openapi_types": (str,),
                    "attribute": "filterBy",
                    "location": "query",
                },
                "commitment_type": {
                    "openapi_types": (CommitmentsCommitmentType,),
                    "attribute": "commitmentType",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_commitments_utilization_timeseries_endpoint = _Endpoint(
            settings={
                "response_type": (CommitmentsUtilizationTimeseriesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/commitments/utilization/timeseries",
                "operation_id": "get_commitments_utilization_timeseries",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "provider": {
                    "required": True,
                    "openapi_types": (CommitmentsProvider,),
                    "attribute": "provider",
                    "location": "query",
                },
                "product": {
                    "openapi_types": (str,),
                    "attribute": "product",
                    "location": "query",
                },
                "product_scope": {
                    "openapi_types": (CommitmentsProductScope,),
                    "attribute": "productScope",
                    "location": "query",
                },
                "start": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "start",
                    "location": "query",
                },
                "end": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "end",
                    "location": "query",
                },
                "filter_by": {
                    "openapi_types": (str,),
                    "attribute": "filterBy",
                    "location": "query",
                },
                "commitment_type": {
                    "openapi_types": (CommitmentsCommitmentType,),
                    "attribute": "commitmentType",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_cost_account_filters_endpoint = _Endpoint(
            settings={
                "response_type": (AccountFiltersResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/account_filters/{cloud_account_id}",
                "operation_id": "get_cost_account_filters",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "cloud_account_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "cloud_account_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_cost_anomaly_endpoint = _Endpoint(
            settings={
                "response_type": (CostAnomalyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/anomalies/{anomaly_id}",
                "operation_id": "get_cost_anomaly",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "anomaly_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "anomaly_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_cost_awscur_config_endpoint = _Endpoint(
            settings={
                "response_type": (AwsCurConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/aws_cur_config/{cloud_account_id}",
                "operation_id": "get_cost_awscur_config",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "cloud_account_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "cloud_account_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_cost_azure_uc_config_endpoint = _Endpoint(
            settings={
                "response_type": (UCConfigPair,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/azure_uc_config/{cloud_account_id}",
                "operation_id": "get_cost_azure_uc_config",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "cloud_account_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "cloud_account_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_cost_gcp_usage_cost_config_endpoint = _Endpoint(
            settings={
                "response_type": (GcpUcConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/gcp_uc_config/{cloud_account_id}",
                "operation_id": "get_cost_gcp_usage_cost_config",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "cloud_account_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "cloud_account_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_cost_tag_description_by_key_endpoint = _Endpoint(
            settings={
                "response_type": (CostTagDescriptionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_descriptions/{tag_key}",
                "operation_id": "get_cost_tag_description_by_key",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "tag_key": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "tag_key",
                    "location": "path",
                },
                "filter_cloud": {
                    "openapi_types": (str,),
                    "attribute": "filter[cloud]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_cost_tag_key_endpoint = _Endpoint(
            settings={
                "response_type": (CostTagKeyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_keys/{tag_key}",
                "operation_id": "get_cost_tag_key",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "tag_key": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "tag_key",
                    "location": "path",
                },
                "filter_metric": {
                    "openapi_types": (str,),
                    "attribute": "filter[metric]",
                    "location": "query",
                },
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 10000,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_cost_tag_metadata_currency_endpoint = _Endpoint(
            settings={
                "response_type": (CostCurrencyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_metadata/currency",
                "operation_id": "get_cost_tag_metadata_currency",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_month": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "filter[month]",
                    "location": "query",
                },
                "filter_provider": {
                    "openapi_types": (str,),
                    "attribute": "filter[provider]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_custom_allocation_rule_endpoint = _Endpoint(
            settings={
                "response_type": (ArbitraryRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/arbitrary_rule/{rule_id}",
                "operation_id": "get_custom_allocation_rule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_custom_costs_file_endpoint = _Endpoint(
            settings={
                "response_type": (CustomCostsFileGetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/custom_costs/{file_id}",
                "operation_id": "get_custom_costs_file",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "file_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "file_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_custom_forecast_endpoint = _Endpoint(
            settings={
                "response_type": (CustomForecastResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/budget/{budget_id}/custom-forecast",
                "operation_id": "get_custom_forecast",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "budget_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "budget_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_tag_pipelines_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": (RulesetResp,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/tags/enrichment/{ruleset_id}",
                "operation_id": "get_tag_pipelines_ruleset",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "ruleset_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_unit_cost_endpoint = _Endpoint(
            settings={
                "response_type": (UnitCostResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/unit_costs/{unit_cost_id}",
                "operation_id": "get_unit_cost",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "unit_cost_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "unit_cost_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_budgets_endpoint = _Endpoint(
            settings={
                "response_type": (BudgetArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/budgets",
                "operation_id": "list_budgets",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_anomalies_endpoint = _Endpoint(
            settings={
                "response_type": (CostAnomaliesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/anomalies",
                "operation_id": "list_cost_anomalies",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "start": {
                    "openapi_types": (int,),
                    "attribute": "start",
                    "location": "query",
                },
                "end": {
                    "openapi_types": (int,),
                    "attribute": "end",
                    "location": "query",
                },
                "filter": {
                    "openapi_types": (str,),
                    "attribute": "filter",
                    "location": "query",
                },
                "min_anomalous_threshold": {
                    "openapi_types": (str,),
                    "attribute": "min_anomalous_threshold",
                    "location": "query",
                },
                "min_cost_threshold": {
                    "openapi_types": (str,),
                    "attribute": "min_cost_threshold",
                    "location": "query",
                },
                "dismissal_cause": {
                    "openapi_types": (str,),
                    "attribute": "dismissal_cause",
                    "location": "query",
                },
                "order_by": {
                    "openapi_types": (str,),
                    "attribute": "order_by",
                    "location": "query",
                },
                "order": {
                    "openapi_types": (str,),
                    "attribute": "order",
                    "location": "query",
                },
                "limit": {
                    "openapi_types": (int,),
                    "attribute": "limit",
                    "location": "query",
                },
                "offset": {
                    "openapi_types": (int,),
                    "attribute": "offset",
                    "location": "query",
                },
                "provider_ids": {
                    "openapi_types": ([str],),
                    "attribute": "provider_ids",
                    "location": "query",
                    "collection_format": "multi",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_awscur_configs_endpoint = _Endpoint(
            settings={
                "response_type": (AwsCURConfigsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/aws_cur_config",
                "operation_id": "list_cost_awscur_configs",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_azure_uc_configs_endpoint = _Endpoint(
            settings={
                "response_type": (AzureUCConfigsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/azure_uc_config",
                "operation_id": "list_cost_azure_uc_configs",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_cloud_accounts_v2_endpoint = _Endpoint(
            settings={
                "response_type": (CloudCostAccountsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/cloud_accounts",
                "operation_id": "list_cost_cloud_accounts_v2",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_cloud": {
                    "validation": {},
                    "openapi_types": (str,),
                    "attribute": "filter[cloud]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_gcp_usage_cost_configs_endpoint = _Endpoint(
            settings={
                "response_type": (GCPUsageCostConfigsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/gcp_uc_config",
                "operation_id": "list_cost_gcp_usage_cost_configs",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_oci_configs_endpoint = _Endpoint(
            settings={
                "response_type": (OCIConfigsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/oci_config",
                "operation_id": "list_cost_oci_configs",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_tag_descriptions_endpoint = _Endpoint(
            settings={
                "response_type": (CostTagDescriptionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_descriptions",
                "operation_id": "list_cost_tag_descriptions",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_cloud": {
                    "openapi_types": (str,),
                    "attribute": "filter[cloud]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_tag_keys_endpoint = _Endpoint(
            settings={
                "response_type": (CostTagKeysResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_keys",
                "operation_id": "list_cost_tag_keys",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_metric": {
                    "openapi_types": (str,),
                    "attribute": "filter[metric]",
                    "location": "query",
                },
                "filter_tags": {
                    "openapi_types": ([str],),
                    "attribute": "filter[tags]",
                    "location": "query",
                    "collection_format": "multi",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_tag_key_sources_endpoint = _Endpoint(
            settings={
                "response_type": (CostTagKeySourcesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_metadata/tag_sources",
                "operation_id": "list_cost_tag_key_sources",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_month": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "filter[month]",
                    "location": "query",
                },
                "filter_provider": {
                    "openapi_types": (str,),
                    "attribute": "filter[provider]",
                    "location": "query",
                },
                "filter_metric": {
                    "openapi_types": (str,),
                    "attribute": "filter[metric]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_tag_metadata_endpoint = _Endpoint(
            settings={
                "response_type": (CostTagKeyMetadataResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_metadata",
                "operation_id": "list_cost_tag_metadata",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_month": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "filter[month]",
                    "location": "query",
                },
                "filter_provider": {
                    "openapi_types": (str,),
                    "attribute": "filter[provider]",
                    "location": "query",
                },
                "filter_metric": {
                    "openapi_types": (str,),
                    "attribute": "filter[metric]",
                    "location": "query",
                },
                "filter_tag_key": {
                    "openapi_types": (str,),
                    "attribute": "filter[tag_key]",
                    "location": "query",
                },
                "filter_daily": {
                    "openapi_types": (CostTagMetadataDailyFilter,),
                    "attribute": "filter[daily]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_tag_metadata_metrics_endpoint = _Endpoint(
            settings={
                "response_type": (CostMetricsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_metadata/metrics",
                "operation_id": "list_cost_tag_metadata_metrics",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_month": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "filter[month]",
                    "location": "query",
                },
                "filter_provider": {
                    "openapi_types": (str,),
                    "attribute": "filter[provider]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_tag_metadata_months_endpoint = _Endpoint(
            settings={
                "response_type": (CostTagMetadataMonthsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_metadata/months",
                "operation_id": "list_cost_tag_metadata_months",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_provider": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "filter[provider]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_tag_metadata_orchestrators_endpoint = _Endpoint(
            settings={
                "response_type": (CostOrchestratorsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_metadata/orchestrators",
                "operation_id": "list_cost_tag_metadata_orchestrators",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_month": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "filter[month]",
                    "location": "query",
                },
                "filter_provider": {
                    "openapi_types": (str,),
                    "attribute": "filter[provider]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cost_tags_endpoint = _Endpoint(
            settings={
                "response_type": (CostTagsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tags",
                "operation_id": "list_cost_tags",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_metric": {
                    "openapi_types": (str,),
                    "attribute": "filter[metric]",
                    "location": "query",
                },
                "filter_match": {
                    "openapi_types": (str,),
                    "attribute": "filter[match]",
                    "location": "query",
                },
                "filter_tags": {
                    "openapi_types": ([str],),
                    "attribute": "filter[tags]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_tag_keys": {
                    "openapi_types": ([str],),
                    "attribute": "filter[tag_keys]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 10000,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_custom_allocation_rules_endpoint = _Endpoint(
            settings={
                "response_type": (ArbitraryRuleResponseArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/arbitrary_rule",
                "operation_id": "list_custom_allocation_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_custom_allocation_rules_status_endpoint = _Endpoint(
            settings={
                "response_type": (ArbitraryRuleStatusResponseArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/arbitrary_rule/status",
                "operation_id": "list_custom_allocation_rules_status",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_custom_costs_files_endpoint = _Endpoint(
            settings={
                "response_type": (CustomCostsFileListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/custom_costs",
                "operation_id": "list_custom_costs_files",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "filter_status": {
                    "openapi_types": (str,),
                    "attribute": "filter[status]",
                    "location": "query",
                },
                "filter_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[name]",
                    "location": "query",
                },
                "filter_provider": {
                    "openapi_types": ([str],),
                    "attribute": "filter[provider]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_tag_pipelines_rulesets_endpoint = _Endpoint(
            settings={
                "response_type": (RulesetRespArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/tags/enrichment",
                "operation_id": "list_tag_pipelines_rulesets",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_tag_pipelines_rulesets_status_endpoint = _Endpoint(
            settings={
                "response_type": (RulesetStatusRespArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/tags/enrichment/status",
                "operation_id": "list_tag_pipelines_rulesets_status",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_unit_costs_endpoint = _Endpoint(
            settings={
                "response_type": (UnitCostsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/unit_costs",
                "operation_id": "list_unit_costs",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._reorder_custom_allocation_rules_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/arbitrary_rule/reorder",
                "operation_id": "reorder_custom_allocation_rules",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ReorderRuleResourceArray,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._reorder_tag_pipelines_rulesets_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/tags/enrichment/reorder",
                "operation_id": "reorder_tag_pipelines_rulesets",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ReorderRulesetResourceArray,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._search_cost_recommendations_endpoint = _Endpoint(
            settings={
                "response_type": (CostRecommendationArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/recommendations",
                "operation_id": "search_cost_recommendations",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 5000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_token": {
                    "openapi_types": (str,),
                    "attribute": "page[token]",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RecommendationsFilterRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_cost_account_filters_endpoint = _Endpoint(
            settings={
                "response_type": (AccountFiltersResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/account_filters/{cloud_account_id}",
                "operation_id": "update_cost_account_filters",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "cloud_account_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "cloud_account_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AccountFiltersPatchRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_cost_awscur_config_endpoint = _Endpoint(
            settings={
                "response_type": (AwsCURConfigsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/aws_cur_config/{cloud_account_id}",
                "operation_id": "update_cost_awscur_config",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "cloud_account_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "cloud_account_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AwsCURConfigPatchRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_cost_azure_uc_configs_endpoint = _Endpoint(
            settings={
                "response_type": (AzureUCConfigPairsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/azure_uc_config/{cloud_account_id}",
                "operation_id": "update_cost_azure_uc_configs",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "cloud_account_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "cloud_account_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AzureUCConfigPatchRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_cost_gcp_usage_cost_config_endpoint = _Endpoint(
            settings={
                "response_type": (GCPUsageCostConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/gcp_uc_config/{cloud_account_id}",
                "operation_id": "update_cost_gcp_usage_cost_config",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "cloud_account_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "cloud_account_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (GCPUsageCostConfigPatchRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_custom_allocation_rule_endpoint = _Endpoint(
            settings={
                "response_type": (ArbitraryRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/arbitrary_rule/{rule_id}",
                "operation_id": "update_custom_allocation_rule",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (ArbitraryCostUpsertRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_custom_costs_file_endpoint = _Endpoint(
            settings={
                "response_type": (CustomCostsFileUploadResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/custom_costs/{file_id}",
                "operation_id": "update_custom_costs_file",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "file_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "file_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CustomCostsFileUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_tag_pipelines_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": (RulesetResp,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/tags/enrichment/{ruleset_id}",
                "operation_id": "update_tag_pipelines_ruleset",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "ruleset_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UpdateRulesetRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_unit_cost_endpoint = _Endpoint(
            settings={
                "response_type": (UnitCostResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/unit_costs/{unit_cost_id}",
                "operation_id": "update_unit_cost",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "unit_cost_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "unit_cost_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UnitCostUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._upload_custom_costs_file_endpoint = _Endpoint(
            settings={
                "response_type": (CustomCostsFileUploadResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/custom_costs",
                "operation_id": "upload_custom_costs_file",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "ai_provider": {
                    "openapi_types": (bool,),
                    "attribute": "ai_provider",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": ([CustomCostsFileLineItem],),
                    "location": "body",
                    "collection_format": "multi",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._upsert_budget_endpoint = _Endpoint(
            settings={
                "response_type": (BudgetWithEntries,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/budget",
                "operation_id": "upsert_budget",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (BudgetWithEntries,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._upsert_cost_tag_description_by_key_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/tag_descriptions/{tag_key}",
                "operation_id": "upsert_cost_tag_description_by_key",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "tag_key": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "tag_key",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CostTagDescriptionUpsertRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._upsert_custom_forecast_endpoint = _Endpoint(
            settings={
                "response_type": (CustomForecastResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/budget/custom-forecast",
                "operation_id": "upsert_custom_forecast",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CustomForecastUpsertRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._validate_budget_endpoint = _Endpoint(
            settings={
                "response_type": (BudgetValidationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cost/budget/validate",
                "operation_id": "validate_budget",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (BudgetValidationRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._validate_csv_budget_endpoint = _Endpoint(
            settings={
                "response_type": (ValidationResponse,),
                "auth": [],
                "endpoint_path": "/api/v2/cost/budget/csv/validate",
                "operation_id": "validate_csv_budget",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._validate_query_endpoint = _Endpoint(
            settings={
                "response_type": (RulesValidateQueryResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/tags/enrichment/validate-query",
                "operation_id": "validate_query",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (RulesValidateQueryRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def aggregate_cost_recommendations(
        self,
        body: RecommendationsAggregateRequest,
    ) -> RecommendationsAggregateResponse:
        """Aggregate cost recommendations.

        Compute counts, sums, and other aggregations over cost recommendations, grouped by fields and
        optionally over time. Use it for totals and breakdowns, and ``SearchCostRecommendations`` to list
        the recommendations themselves.

        Recommendations are generated once a day for each organization. Each run, called a generation,
        is a complete snapshot of the organization's recommendations, and all of its events carry the
        time of the run. The request aggregates the events with ``from`` <= timestamp < ``to`` (returned in
        ``meta.window`` ). Any 24-hour range holds exactly one generation, so the default range, the last
        24 hours, aggregates the current recommendations. A compute without ``type`` is a ``total`` , one value
        per bucket, unless it sets ``interval`` or the range holds more than one generation; then it is a
        ``timeseries``. With ``interval: 1d`` , the default, each point is one generation, and its ``time`` is
        00:00 UTC on the day of that generation. ``interval`` is a whole number of days, and a timeseries can have
        at most 100 points. A ``type: total`` compute over more than one generation aggregates every
        generation in the range, so ``count`` counts each recommendation once per generation it is in;
        use ``cardinality`` of ``@id`` to count distinct recommendations.

        ``@a.b`` refers to the recommendation attribute ``a.b`` ( ``custom.a.b`` in a search ``projection`` ), and a
        bare ``a`` refers to the tag ``a`` ( ``tag.a`` in a search ``projection`` ). Group by ``@cloud_provider``
        along with ``@resource_type`` , because a resource type name isn't unique across cloud providers.

        Savings and costs are daily amounts, so a ``sum`` over one generation, such as the default range or a
        point with ``interval: 1d`` , is a daily total: multiply it by 30 for a monthly amount or by 365 for a
        yearly amount. A ``sum`` over several generations adds up each generation's daily amount.
        Any compute on ``@potential_daily_savings`` or ``@daily_cost`` , except ``count`` and ``cardinality`` , is
        monetary. Datadog never combines amounts in different currencies, so the response also groups the
        buckets by currency and gives it in each bucket's ``currency``. Computes on other money attributes
        aren't grouped by currency; add their currency attribute to ``group_by`` yourself.

        Buckets use the status recorded with each recommendation, which can take up to about 3 minutes to
        reflect a dismissal or work item change. ``meta.recently_changed`` says how many matching
        recommendations changed status in that time, so may be counted under their previous status.

        The response isn't paginated: each ``group_by`` field returns at most its ``limit`` buckets. A request
        that doesn't complete in time returns a 504 error; retry it later.

        :type body: RecommendationsAggregateRequest
        :rtype: RecommendationsAggregateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._aggregate_cost_recommendations_endpoint.call_with_http_info(**kwargs)

    def create_cost_awscur_config(
        self,
        body: AwsCURConfigPostRequest,
    ) -> AwsCurConfigResponse:
        """Create Cloud Cost Management AWS CUR config.

        Create a Cloud Cost Management account for an AWS CUR config.

        :type body: AwsCURConfigPostRequest
        :rtype: AwsCurConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_cost_awscur_config_endpoint.call_with_http_info(**kwargs)

    def create_cost_azure_uc_configs(
        self,
        body: AzureUCConfigPostRequest,
    ) -> AzureUCConfigPairsResponse:
        """Create Cloud Cost Management Azure configs.

        Create a Cloud Cost Management account for an Azure config.

        :type body: AzureUCConfigPostRequest
        :rtype: AzureUCConfigPairsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_cost_azure_uc_configs_endpoint.call_with_http_info(**kwargs)

    def create_cost_gcp_usage_cost_config(
        self,
        body: GCPUsageCostConfigPostRequest,
    ) -> GCPUsageCostConfigResponse:
        """Create Google Cloud Usage Cost config.

        Create a Cloud Cost Management account for an Google Cloud Usage Cost config.

        :type body: GCPUsageCostConfigPostRequest
        :rtype: GCPUsageCostConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_cost_gcp_usage_cost_config_endpoint.call_with_http_info(**kwargs)

    def create_custom_allocation_rule(
        self,
        body: ArbitraryCostUpsertRequest,
    ) -> ArbitraryRuleResponse:
        """Create custom allocation rule.

        Create a new custom allocation rule with the specified filters and allocation strategy.

        **Strategy Methods:**

        * **PROPORTIONAL/EVEN** : Allocates costs proportionally/evenly based on existing costs. Requires: granularity, allocated_by_tag_keys. Optional: based_on_costs, allocated_by_filters, evaluate_grouped_by_tag_keys, evaluate_grouped_by_filters.
        * **PROPORTIONAL_TIMESERIES/EVEN_TIMESERIES** : Allocates based on timeseries data. Requires: granularity, based_on_timeseries. Optional: evaluate_grouped_by_tag_keys.
        * **PERCENT** : Allocates fixed percentages to specific tags. Requires: allocated_by (array of percentage allocations).

        **Filter Conditions:**

        * Use **value** for single-value conditions: "is", "is not", "contains", "=", "!=", "like", "not like"
        * Use **values** for multi-value conditions: "in", "not in"
        * Cannot use both value and values simultaneously.

        **Supported operators** : is, is not, contains, in, not in, =, !=, like, not like

        :type body: ArbitraryCostUpsertRequest
        :rtype: ArbitraryRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_custom_allocation_rule_endpoint.call_with_http_info(**kwargs)

    def create_tag_pipelines_ruleset(
        self,
        body: CreateRulesetRequest,
    ) -> RulesetResp:
        """Create tag pipeline ruleset.

        Create a new tag pipeline ruleset with the specified rules and configuration

        :type body: CreateRulesetRequest
        :rtype: RulesetResp
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_tag_pipelines_ruleset_endpoint.call_with_http_info(**kwargs)

    def create_unit_cost(
        self,
        body: UnitCostCreateRequest,
    ) -> UnitCostResponse:
        """Create a unit cost.

        Create an ROI metric (unit cost) using the given numerator and denominator queries.

        :type body: UnitCostCreateRequest
        :rtype: UnitCostResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_unit_cost_endpoint.call_with_http_info(**kwargs)

    def delete_budget(
        self,
        budget_id: str,
    ) -> None:
        """Delete budget.

        Delete a budget

        :param budget_id: Budget id.
        :type budget_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["budget_id"] = budget_id

        return self._delete_budget_endpoint.call_with_http_info(**kwargs)

    def delete_cost_awscur_config(
        self,
        cloud_account_id: int,
    ) -> None:
        """Delete Cloud Cost Management AWS CUR config.

        Archive a Cloud Cost Management Account.

        :param cloud_account_id: Cloud Account id.
        :type cloud_account_id: int
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["cloud_account_id"] = cloud_account_id

        return self._delete_cost_awscur_config_endpoint.call_with_http_info(**kwargs)

    def delete_cost_azure_uc_config(
        self,
        cloud_account_id: int,
    ) -> None:
        """Delete Cloud Cost Management Azure config.

        Archive a Cloud Cost Management Account.

        :param cloud_account_id: Cloud Account id.
        :type cloud_account_id: int
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["cloud_account_id"] = cloud_account_id

        return self._delete_cost_azure_uc_config_endpoint.call_with_http_info(**kwargs)

    def delete_cost_gcp_usage_cost_config(
        self,
        cloud_account_id: int,
    ) -> None:
        """Delete Google Cloud Usage Cost config.

        Archive a Cloud Cost Management account.

        :param cloud_account_id: Cloud Account id.
        :type cloud_account_id: int
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["cloud_account_id"] = cloud_account_id

        return self._delete_cost_gcp_usage_cost_config_endpoint.call_with_http_info(**kwargs)

    def delete_cost_tag_description_by_key(
        self,
        tag_key: str,
        *,
        cloud: Union[str, UnsetType] = unset,
    ) -> None:
        """Delete a Cloud Cost Management tag description.

        Delete a Cloud Cost Management tag key description. When ``cloud`` is omitted, deletes every description for the tag key, falling back to Datadog's global default when available. When ``cloud`` is provided, deletes only the description scoped to that cloud provider.

        :param tag_key: The tag key whose description is being deleted.
        :type tag_key: str
        :param cloud: Cloud provider to scope the deletion to (for example, ``aws`` ). Omit to delete every description for the tag key.
        :type cloud: str, optional
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["tag_key"] = tag_key

        if cloud is not unset:
            kwargs["cloud"] = cloud

        return self._delete_cost_tag_description_by_key_endpoint.call_with_http_info(**kwargs)

    def delete_custom_allocation_rule(
        self,
        rule_id: int,
    ) -> None:
        """Delete custom allocation rule.

        Delete a custom allocation rule - Delete an existing custom allocation rule by its ID

        :param rule_id: The unique identifier of the custom allocation rule
        :type rule_id: int
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_custom_allocation_rule_endpoint.call_with_http_info(**kwargs)

    def delete_custom_costs_file(
        self,
        file_id: str,
    ) -> None:
        """Delete Custom Costs file.

        Delete the specified Custom Costs file.

        :param file_id: File ID.
        :type file_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["file_id"] = file_id

        return self._delete_custom_costs_file_endpoint.call_with_http_info(**kwargs)

    def delete_custom_forecast(
        self,
        budget_id: str,
    ) -> None:
        """Delete a budget's custom forecast.

        Delete the custom forecast for a budget.

        :param budget_id: Budget id.
        :type budget_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["budget_id"] = budget_id

        return self._delete_custom_forecast_endpoint.call_with_http_info(**kwargs)

    def delete_tag_pipelines_ruleset(
        self,
        ruleset_id: str,
    ) -> None:
        """Delete tag pipeline ruleset.

        Delete a tag pipeline ruleset - Delete an existing tag pipeline ruleset by its ID

        :param ruleset_id: The unique identifier of the ruleset
        :type ruleset_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_id"] = ruleset_id

        return self._delete_tag_pipelines_ruleset_endpoint.call_with_http_info(**kwargs)

    def delete_unit_cost(
        self,
        unit_cost_id: UUID,
    ) -> None:
        """Delete a unit cost.

        Delete an ROI metric (unit cost).

        :param unit_cost_id: The UUID of the unit cost.
        :type unit_cost_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["unit_cost_id"] = unit_cost_id

        return self._delete_unit_cost_endpoint.call_with_http_info(**kwargs)

    def generate_cost_tag_description_by_key(
        self,
        tag_key: str,
    ) -> GenerateCostTagDescriptionResponse:
        """Generate a Cloud Cost Management tag description.

        Use AI to draft a Cloud Cost Management tag key description based on associated cost data. The generated description is returned in the response and is not persisted by this endpoint; follow up with ``UpsertCostTagDescriptionByKey`` to save it.

        :param tag_key: The tag key to generate an AI description for.
        :type tag_key: str
        :rtype: GenerateCostTagDescriptionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["tag_key"] = tag_key

        return self._generate_cost_tag_description_by_key_endpoint.call_with_http_info(**kwargs)

    def get_budget(
        self,
        budget_id: str,
        *,
        actual: Union[bool, UnsetType] = unset,
        forecast: Union[bool, UnsetType] = unset,
        start: Union[int, UnsetType] = unset,
        end: Union[int, UnsetType] = unset,
    ) -> BudgetWithEntries:
        """Get budget.

        Get a budget by ID. Pass ``actual=true`` or ``forecast=true`` to include cost data in the response. Use ``start`` and ``end`` (millisecond epochs, both required) to set the cost window. When ``forecast=true`` , each entry also includes ``ootb_forecast`` (the ML forecast before overrides) and ``custom_forecast`` ( ``null`` if no override is set, a number if one is).

        :param budget_id: Budget id.
        :type budget_id: str
        :param actual: When ``true`` , includes actual cost data in the response.
        :type actual: bool, optional
        :param forecast: When ``true`` , includes forecast cost data in the response, including ``ootb_forecast`` and ``custom_forecast`` per entry.
        :type forecast: bool, optional
        :param start: Start of the cost window in milliseconds since epoch. Must be used together with ``end``.
        :type start: int, optional
        :param end: End of the cost window in milliseconds since epoch. Must be used together with ``start``.
        :type end: int, optional
        :rtype: BudgetWithEntries
        """
        kwargs: Dict[str, Any] = {}
        kwargs["budget_id"] = budget_id

        if actual is not unset:
            kwargs["actual"] = actual

        if forecast is not unset:
            kwargs["forecast"] = forecast

        if start is not unset:
            kwargs["start"] = start

        if end is not unset:
            kwargs["end"] = end

        return self._get_budget_endpoint.call_with_http_info(**kwargs)

    def get_commitments_commitment_list(
        self,
        provider: CommitmentsProvider,
        start: int,
        end: int,
        *,
        product: Union[str, UnsetType] = unset,
        product_scope: Union[CommitmentsProductScope, UnsetType] = unset,
        filter_by: Union[str, UnsetType] = unset,
        commitment_type: Union[CommitmentsCommitmentType, UnsetType] = unset,
    ) -> CommitmentsListResponse:
        """Get commitments list.

        Get a list of individual cloud commitments (Reserved Instances, Savings Plans, Azure pre-purchase plans, or GCP Flex committed use discounts) with their utilization details. The response schema varies based on the provider, product, and commitment type.

        :param provider: Cloud provider for commitment programs (aws, azure, or gcp).
        :type provider: CommitmentsProvider
        :param start: Start of the query time range in Unix milliseconds.
        :type start: int
        :param end: End of the query time range in Unix milliseconds.
        :type end: int
        :param product: Cloud product identifier (for example, ``ec2`` , ``rds`` , ``virtualmachines`` ). Required for ``aws`` , and for ``azure``
            when ``productScope`` is ``single`` , except when ``commitmentType`` is ``ppp``. Omit it for ``gcp``.
        :type product: str, optional
        :param product_scope: Whether an Azure request covers a single product or all products. When set to ``all`` , ``product`` is ignored.
            Defaults to ``single``.
        :type product_scope: CommitmentsProductScope, optional
        :param filter_by: Optional filter expression to narrow down results.
        :type filter_by: str, optional
        :param commitment_type: Type of commitment to query: ``ri`` for Reserved Instances, ``sp`` for Savings Plans, ``ppp`` for Azure pre-purchase
            plans (commitments list only, when enabled for your organization), or ``flex-cud`` for GCP Flex committed use
            discounts. Defaults to ``flex-cud`` for ``gcp`` , and to ``ri`` otherwise.
        :type commitment_type: CommitmentsCommitmentType, optional
        :rtype: CommitmentsListResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["provider"] = provider

        if product is not unset:
            kwargs["product"] = product

        if product_scope is not unset:
            kwargs["product_scope"] = product_scope

        kwargs["start"] = start

        kwargs["end"] = end

        if filter_by is not unset:
            kwargs["filter_by"] = filter_by

        if commitment_type is not unset:
            kwargs["commitment_type"] = commitment_type

        return self._get_commitments_commitment_list_endpoint.call_with_http_info(**kwargs)

    def get_commitments_coverage_scalar(
        self,
        provider: CommitmentsProvider,
        start: int,
        end: int,
        *,
        product: Union[str, UnsetType] = unset,
        product_scope: Union[CommitmentsProductScope, UnsetType] = unset,
        filter_by: Union[str, UnsetType] = unset,
    ) -> CommitmentsCoverageScalarResponse:
        """Get commitments coverage (scalar).

        Get scalar coverage metrics for cloud commitment programs, including hours and cost coverage percentages.

        :param provider: Cloud provider for commitment programs (aws, azure, or gcp).
        :type provider: CommitmentsProvider
        :param start: Start of the query time range in Unix milliseconds.
        :type start: int
        :param end: End of the query time range in Unix milliseconds.
        :type end: int
        :param product: Cloud product identifier (for example, ``ec2`` , ``rds`` , ``virtualmachines`` ). Required for ``aws`` , and for ``azure``
            when ``productScope`` is ``single`` , except when ``commitmentType`` is ``ppp``. Omit it for ``gcp``.
        :type product: str, optional
        :param product_scope: Whether an Azure request covers a single product or all products. When set to ``all`` , ``product`` is ignored.
            Defaults to ``single``.
        :type product_scope: CommitmentsProductScope, optional
        :param filter_by: Optional filter expression to narrow down results.
        :type filter_by: str, optional
        :rtype: CommitmentsCoverageScalarResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["provider"] = provider

        if product is not unset:
            kwargs["product"] = product

        if product_scope is not unset:
            kwargs["product_scope"] = product_scope

        kwargs["start"] = start

        kwargs["end"] = end

        if filter_by is not unset:
            kwargs["filter_by"] = filter_by

        return self._get_commitments_coverage_scalar_endpoint.call_with_http_info(**kwargs)

    def get_commitments_coverage_timeseries(
        self,
        provider: CommitmentsProvider,
        start: int,
        end: int,
        *,
        product: Union[str, UnsetType] = unset,
        product_scope: Union[CommitmentsProductScope, UnsetType] = unset,
        filter_by: Union[str, UnsetType] = unset,
    ) -> CommitmentsCoverageTimeseriesResponse:
        """Get commitments coverage (timeseries).

        Get timeseries coverage metrics for cloud commitment programs, broken down by coverage type for both hours and cost. AWS and Azure report Reserved Instances, Savings Plans, On-Demand, and Spot. GCP reports Flex Committed Use Discounts and On-Demand.

        :param provider: Cloud provider for commitment programs (aws, azure, or gcp).
        :type provider: CommitmentsProvider
        :param start: Start of the query time range in Unix milliseconds.
        :type start: int
        :param end: End of the query time range in Unix milliseconds.
        :type end: int
        :param product: Cloud product identifier (for example, ``ec2`` , ``rds`` , ``virtualmachines`` ). Required for ``aws`` , and for ``azure``
            when ``productScope`` is ``single`` , except when ``commitmentType`` is ``ppp``. Omit it for ``gcp``.
        :type product: str, optional
        :param product_scope: Whether an Azure request covers a single product or all products. When set to ``all`` , ``product`` is ignored.
            Defaults to ``single``.
        :type product_scope: CommitmentsProductScope, optional
        :param filter_by: Optional filter expression to narrow down results.
        :type filter_by: str, optional
        :rtype: CommitmentsCoverageTimeseriesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["provider"] = provider

        if product is not unset:
            kwargs["product"] = product

        if product_scope is not unset:
            kwargs["product_scope"] = product_scope

        kwargs["start"] = start

        kwargs["end"] = end

        if filter_by is not unset:
            kwargs["filter_by"] = filter_by

        return self._get_commitments_coverage_timeseries_endpoint.call_with_http_info(**kwargs)

    def get_commitments_on_demand_hotspots_scalar(
        self,
        provider: CommitmentsProvider,
        start: int,
        end: int,
        *,
        product: Union[str, UnsetType] = unset,
        product_scope: Union[CommitmentsProductScope, UnsetType] = unset,
        filter_by: Union[str, UnsetType] = unset,
    ) -> CommitmentsOnDemandHotspotsScalarResponse:
        """Get commitments on-demand hot spots (scalar).

        Get scalar on-demand hot-spots data for cloud commitment programs, showing per-dimension breakdowns of on-demand spending with coverage metrics and potential savings.

        :param provider: Cloud provider for commitment programs (aws, azure, or gcp).
        :type provider: CommitmentsProvider
        :param start: Start of the query time range in Unix milliseconds.
        :type start: int
        :param end: End of the query time range in Unix milliseconds.
        :type end: int
        :param product: Cloud product identifier (for example, ``ec2`` , ``rds`` , ``virtualmachines`` ). Required for ``aws`` , and for ``azure``
            when ``productScope`` is ``single`` , except when ``commitmentType`` is ``ppp``. Omit it for ``gcp``.
        :type product: str, optional
        :param product_scope: Whether an Azure request covers a single product or all products. When set to ``all`` , ``product`` is ignored.
            Defaults to ``single``.
        :type product_scope: CommitmentsProductScope, optional
        :param filter_by: Optional filter expression to narrow down results.
        :type filter_by: str, optional
        :rtype: CommitmentsOnDemandHotspotsScalarResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["provider"] = provider

        if product is not unset:
            kwargs["product"] = product

        if product_scope is not unset:
            kwargs["product_scope"] = product_scope

        kwargs["start"] = start

        kwargs["end"] = end

        if filter_by is not unset:
            kwargs["filter_by"] = filter_by

        return self._get_commitments_on_demand_hotspots_scalar_endpoint.call_with_http_info(**kwargs)

    def get_commitments_savings_scalar(
        self,
        provider: CommitmentsProvider,
        start: int,
        end: int,
        *,
        product: Union[str, UnsetType] = unset,
        product_scope: Union[CommitmentsProductScope, UnsetType] = unset,
        filter_by: Union[str, UnsetType] = unset,
    ) -> CommitmentsSavingsScalarResponse:
        """Get commitments savings (scalar).

        Get scalar savings metrics for cloud commitment programs, including realized savings and effective savings rate.

        :param provider: Cloud provider for commitment programs (aws, azure, or gcp).
        :type provider: CommitmentsProvider
        :param start: Start of the query time range in Unix milliseconds.
        :type start: int
        :param end: End of the query time range in Unix milliseconds.
        :type end: int
        :param product: Cloud product identifier (for example, ``ec2`` , ``rds`` , ``virtualmachines`` ). Required for ``aws`` , and for ``azure``
            when ``productScope`` is ``single`` , except when ``commitmentType`` is ``ppp``. Omit it for ``gcp``.
        :type product: str, optional
        :param product_scope: Whether an Azure request covers a single product or all products. When set to ``all`` , ``product`` is ignored.
            Defaults to ``single``.
        :type product_scope: CommitmentsProductScope, optional
        :param filter_by: Optional filter expression to narrow down results.
        :type filter_by: str, optional
        :rtype: CommitmentsSavingsScalarResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["provider"] = provider

        if product is not unset:
            kwargs["product"] = product

        if product_scope is not unset:
            kwargs["product_scope"] = product_scope

        kwargs["start"] = start

        kwargs["end"] = end

        if filter_by is not unset:
            kwargs["filter_by"] = filter_by

        return self._get_commitments_savings_scalar_endpoint.call_with_http_info(**kwargs)

    def get_commitments_savings_timeseries(
        self,
        provider: CommitmentsProvider,
        start: int,
        end: int,
        *,
        product: Union[str, UnsetType] = unset,
        product_scope: Union[CommitmentsProductScope, UnsetType] = unset,
        filter_by: Union[str, UnsetType] = unset,
    ) -> CommitmentsSavingsTimeseriesResponse:
        """Get commitments savings (timeseries).

        Get timeseries savings metrics for cloud commitment programs, including actual cost, on-demand equivalent cost, realized savings, and effective savings rate over time.

        :param provider: Cloud provider for commitment programs (aws, azure, or gcp).
        :type provider: CommitmentsProvider
        :param start: Start of the query time range in Unix milliseconds.
        :type start: int
        :param end: End of the query time range in Unix milliseconds.
        :type end: int
        :param product: Cloud product identifier (for example, ``ec2`` , ``rds`` , ``virtualmachines`` ). Required for ``aws`` , and for ``azure``
            when ``productScope`` is ``single`` , except when ``commitmentType`` is ``ppp``. Omit it for ``gcp``.
        :type product: str, optional
        :param product_scope: Whether an Azure request covers a single product or all products. When set to ``all`` , ``product`` is ignored.
            Defaults to ``single``.
        :type product_scope: CommitmentsProductScope, optional
        :param filter_by: Optional filter expression to narrow down results.
        :type filter_by: str, optional
        :rtype: CommitmentsSavingsTimeseriesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["provider"] = provider

        if product is not unset:
            kwargs["product"] = product

        if product_scope is not unset:
            kwargs["product_scope"] = product_scope

        kwargs["start"] = start

        kwargs["end"] = end

        if filter_by is not unset:
            kwargs["filter_by"] = filter_by

        return self._get_commitments_savings_timeseries_endpoint.call_with_http_info(**kwargs)

    def get_commitments_utilization_scalar(
        self,
        provider: CommitmentsProvider,
        start: int,
        end: int,
        *,
        product: Union[str, UnsetType] = unset,
        product_scope: Union[CommitmentsProductScope, UnsetType] = unset,
        filter_by: Union[str, UnsetType] = unset,
        commitment_type: Union[CommitmentsCommitmentType, UnsetType] = unset,
    ) -> CommitmentsUtilizationScalarResponse:
        """Get commitments utilization (scalar).

        Get scalar utilization metrics for cloud commitment programs, including utilization percentage and unused cost.

        :param provider: Cloud provider for commitment programs (aws, azure, or gcp).
        :type provider: CommitmentsProvider
        :param start: Start of the query time range in Unix milliseconds.
        :type start: int
        :param end: End of the query time range in Unix milliseconds.
        :type end: int
        :param product: Cloud product identifier (for example, ``ec2`` , ``rds`` , ``virtualmachines`` ). Required for ``aws`` , and for ``azure``
            when ``productScope`` is ``single`` , except when ``commitmentType`` is ``ppp``. Omit it for ``gcp``.
        :type product: str, optional
        :param product_scope: Whether an Azure request covers a single product or all products. When set to ``all`` , ``product`` is ignored.
            Defaults to ``single``.
        :type product_scope: CommitmentsProductScope, optional
        :param filter_by: Optional filter expression to narrow down results.
        :type filter_by: str, optional
        :param commitment_type: Type of commitment to query: ``ri`` for Reserved Instances, ``sp`` for Savings Plans, ``ppp`` for Azure pre-purchase
            plans (commitments list only, when enabled for your organization), or ``flex-cud`` for GCP Flex committed use
            discounts. Defaults to ``flex-cud`` for ``gcp`` , and to ``ri`` otherwise.
        :type commitment_type: CommitmentsCommitmentType, optional
        :rtype: CommitmentsUtilizationScalarResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["provider"] = provider

        if product is not unset:
            kwargs["product"] = product

        if product_scope is not unset:
            kwargs["product_scope"] = product_scope

        kwargs["start"] = start

        kwargs["end"] = end

        if filter_by is not unset:
            kwargs["filter_by"] = filter_by

        if commitment_type is not unset:
            kwargs["commitment_type"] = commitment_type

        return self._get_commitments_utilization_scalar_endpoint.call_with_http_info(**kwargs)

    def get_commitments_utilization_timeseries(
        self,
        provider: CommitmentsProvider,
        start: int,
        end: int,
        *,
        product: Union[str, UnsetType] = unset,
        product_scope: Union[CommitmentsProductScope, UnsetType] = unset,
        filter_by: Union[str, UnsetType] = unset,
        commitment_type: Union[CommitmentsCommitmentType, UnsetType] = unset,
    ) -> CommitmentsUtilizationTimeseriesResponse:
        """Get commitments utilization (timeseries).

        Get timeseries utilization metrics for cloud commitment programs, including used and unused cost series over time.

        :param provider: Cloud provider for commitment programs (aws, azure, or gcp).
        :type provider: CommitmentsProvider
        :param start: Start of the query time range in Unix milliseconds.
        :type start: int
        :param end: End of the query time range in Unix milliseconds.
        :type end: int
        :param product: Cloud product identifier (for example, ``ec2`` , ``rds`` , ``virtualmachines`` ). Required for ``aws`` , and for ``azure``
            when ``productScope`` is ``single`` , except when ``commitmentType`` is ``ppp``. Omit it for ``gcp``.
        :type product: str, optional
        :param product_scope: Whether an Azure request covers a single product or all products. When set to ``all`` , ``product`` is ignored.
            Defaults to ``single``.
        :type product_scope: CommitmentsProductScope, optional
        :param filter_by: Optional filter expression to narrow down results.
        :type filter_by: str, optional
        :param commitment_type: Type of commitment to query: ``ri`` for Reserved Instances, ``sp`` for Savings Plans, ``ppp`` for Azure pre-purchase
            plans (commitments list only, when enabled for your organization), or ``flex-cud`` for GCP Flex committed use
            discounts. Defaults to ``flex-cud`` for ``gcp`` , and to ``ri`` otherwise.
        :type commitment_type: CommitmentsCommitmentType, optional
        :rtype: CommitmentsUtilizationTimeseriesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["provider"] = provider

        if product is not unset:
            kwargs["product"] = product

        if product_scope is not unset:
            kwargs["product_scope"] = product_scope

        kwargs["start"] = start

        kwargs["end"] = end

        if filter_by is not unset:
            kwargs["filter_by"] = filter_by

        if commitment_type is not unset:
            kwargs["commitment_type"] = commitment_type

        return self._get_commitments_utilization_timeseries_endpoint.call_with_http_info(**kwargs)

    def get_cost_account_filters(
        self,
        cloud_account_id: int,
    ) -> AccountFiltersResponse:
        """Get account filters.

        Get the account filters for a cloud account (AWS CUR 1.0/2.0, OCI, and other clouds).

        :param cloud_account_id: Cloud Account id.
        :type cloud_account_id: int
        :rtype: AccountFiltersResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["cloud_account_id"] = cloud_account_id

        return self._get_cost_account_filters_endpoint.call_with_http_info(**kwargs)

    def get_cost_anomaly(
        self,
        anomaly_id: str,
    ) -> CostAnomalyResponse:
        """Get cost anomaly.

        Get a detected Cloud Cost Management anomaly by UUID.

        :param anomaly_id: The UUID of the cost anomaly.
        :type anomaly_id: str
        :rtype: CostAnomalyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["anomaly_id"] = anomaly_id

        return self._get_cost_anomaly_endpoint.call_with_http_info(**kwargs)

    def get_cost_awscur_config(
        self,
        cloud_account_id: int,
    ) -> AwsCurConfigResponse:
        """Get cost AWS CUR config.

        Get a specific AWS CUR config.

        :param cloud_account_id: The unique identifier of the cloud account
        :type cloud_account_id: int
        :rtype: AwsCurConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["cloud_account_id"] = cloud_account_id

        return self._get_cost_awscur_config_endpoint.call_with_http_info(**kwargs)

    def get_cost_azure_uc_config(
        self,
        cloud_account_id: int,
    ) -> UCConfigPair:
        """Get cost Azure UC config.

        Get a specific Azure config.

        :param cloud_account_id: The unique identifier of the cloud account
        :type cloud_account_id: int
        :rtype: UCConfigPair
        """
        kwargs: Dict[str, Any] = {}
        kwargs["cloud_account_id"] = cloud_account_id

        return self._get_cost_azure_uc_config_endpoint.call_with_http_info(**kwargs)

    def get_cost_gcp_usage_cost_config(
        self,
        cloud_account_id: int,
    ) -> GcpUcConfigResponse:
        """Get Google Cloud Usage Cost config.

        Get a specific Google Cloud Usage Cost config.

        :param cloud_account_id: The unique identifier of the cloud account
        :type cloud_account_id: int
        :rtype: GcpUcConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["cloud_account_id"] = cloud_account_id

        return self._get_cost_gcp_usage_cost_config_endpoint.call_with_http_info(**kwargs)

    def get_cost_tag_description_by_key(
        self,
        tag_key: str,
        *,
        filter_cloud: Union[str, UnsetType] = unset,
    ) -> CostTagDescriptionResponse:
        """Get a Cloud Cost Management tag description.

        Get the Cloud Cost Management description for a single tag key. Use ``filter[cloud]`` to scope the lookup to a specific cloud provider; when omitted, the response resolves the description in fallback order (cloud-specific organization override, then cloudless organization default, then Datadog's global default).

        :param tag_key: The tag key whose description is being fetched.
        :type tag_key: str
        :param filter_cloud: Cloud provider to scope the lookup to (for example, ``aws`` ). Omit to use the resolved fallback.
        :type filter_cloud: str, optional
        :rtype: CostTagDescriptionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["tag_key"] = tag_key

        if filter_cloud is not unset:
            kwargs["filter_cloud"] = filter_cloud

        return self._get_cost_tag_description_by_key_endpoint.call_with_http_info(**kwargs)

    def get_cost_tag_key(
        self,
        tag_key: str,
        *,
        filter_metric: Union[str, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> CostTagKeyResponse:
        """Get a Cloud Cost Management tag key.

        Get details for a specific Cloud Cost Management tag key, including example tag values and description.

        :param tag_key: The Cloud Cost Management tag key. Tag keys can contain forward slashes (for example, ``kubernetes/instance`` ).
        :type tag_key: str
        :param filter_metric: The Cloud Cost Management metric to scope the tag key details to. When omitted, returns details across all metrics.
        :type filter_metric: str, optional
        :param page_size: Controls the size of the internal tag value search scope. This does **not** restrict the number of example tag values returned in the response. Defaults to 50, maximum 10000.
        :type page_size: int, optional
        :rtype: CostTagKeyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["tag_key"] = tag_key

        if filter_metric is not unset:
            kwargs["filter_metric"] = filter_metric

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._get_cost_tag_key_endpoint.call_with_http_info(**kwargs)

    def get_cost_tag_metadata_currency(
        self,
        filter_month: str,
        *,
        filter_provider: Union[str, UnsetType] = unset,
    ) -> CostCurrencyResponse:
        """Get the Cloud Cost Management billing currency.

        Get the dominant billing currency observed in Cloud Cost Management data for the requested period. The response wraps the currency in a JSON:API ``data`` array containing at most one entry; the array is empty when no currency data is available.

        :param filter_month: The month to scope the query to, in ``YYYY-MM`` format.
        :type filter_month: str
        :param filter_provider: Filter results to a specific provider. Common cloud values are ``aws`` , ``azure`` , ``gcp`` , ``Oracle`` (OCI), and ``custom``. SaaS billing integrations (for example, ``Snowflake`` , ``MongoDB`` , ``Databricks`` ) are also accepted using their display-name string. Values are case-sensitive.
        :type filter_provider: str, optional
        :rtype: CostCurrencyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["filter_month"] = filter_month

        if filter_provider is not unset:
            kwargs["filter_provider"] = filter_provider

        return self._get_cost_tag_metadata_currency_endpoint.call_with_http_info(**kwargs)

    def get_custom_allocation_rule(
        self,
        rule_id: int,
    ) -> ArbitraryRuleResponse:
        """Get custom allocation rule.

        Get a specific custom allocation rule - Retrieve a specific custom allocation rule by its ID

        :param rule_id: The unique identifier of the custom allocation rule
        :type rule_id: int
        :rtype: ArbitraryRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_custom_allocation_rule_endpoint.call_with_http_info(**kwargs)

    def get_custom_costs_file(
        self,
        file_id: str,
    ) -> CustomCostsFileGetResponse:
        """Get Custom Costs file.

        Fetch the specified Custom Costs file.

        :param file_id: File ID.
        :type file_id: str
        :rtype: CustomCostsFileGetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["file_id"] = file_id

        return self._get_custom_costs_file_endpoint.call_with_http_info(**kwargs)

    def get_custom_forecast(
        self,
        budget_id: str,
    ) -> CustomForecastResponse:
        """Get a budget's custom forecast.

        Get the custom forecast for a budget.

        :param budget_id: Budget id.
        :type budget_id: str
        :rtype: CustomForecastResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["budget_id"] = budget_id

        return self._get_custom_forecast_endpoint.call_with_http_info(**kwargs)

    def get_tag_pipelines_ruleset(
        self,
        ruleset_id: str,
    ) -> RulesetResp:
        """Get a tag pipeline ruleset.

        Get a specific tag pipeline ruleset - Retrieve a specific tag pipeline ruleset by its ID

        :param ruleset_id: The unique identifier of the ruleset
        :type ruleset_id: str
        :rtype: RulesetResp
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_id"] = ruleset_id

        return self._get_tag_pipelines_ruleset_endpoint.call_with_http_info(**kwargs)

    def get_unit_cost(
        self,
        unit_cost_id: UUID,
    ) -> UnitCostResponse:
        """Get a unit cost.

        Retrieve an ROI metric (unit cost) by UUID.

        :param unit_cost_id: The UUID of the unit cost.
        :type unit_cost_id: UUID
        :rtype: UnitCostResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["unit_cost_id"] = unit_cost_id

        return self._get_unit_cost_endpoint.call_with_http_info(**kwargs)

    def list_budgets(
        self,
    ) -> BudgetArray:
        """List budgets.

        List budgets.

        :rtype: BudgetArray
        """
        kwargs: Dict[str, Any] = {}
        return self._list_budgets_endpoint.call_with_http_info(**kwargs)

    def list_cost_anomalies(
        self,
        *,
        start: Union[int, UnsetType] = unset,
        end: Union[int, UnsetType] = unset,
        filter: Union[str, UnsetType] = unset,
        min_anomalous_threshold: Union[str, UnsetType] = unset,
        min_cost_threshold: Union[str, UnsetType] = unset,
        dismissal_cause: Union[str, UnsetType] = unset,
        order_by: Union[str, UnsetType] = unset,
        order: Union[str, UnsetType] = unset,
        limit: Union[int, UnsetType] = unset,
        offset: Union[int, UnsetType] = unset,
        provider_ids: Union[List[str], UnsetType] = unset,
    ) -> CostAnomaliesResponse:
        """List cost anomalies.

        List detected Cloud Cost Management anomalies for the organization.

        :param start: Start time as Unix milliseconds. Defaults to the start of the latest stable seven-day window.
        :type start: int, optional
        :param end: End time as Unix milliseconds. Defaults to the end of the latest stable seven-day window.
        :type end: int, optional
        :param filter: Optional JSON object mapping cost tag keys to allowed values, for example ``{"team":["payments"],"env":["prod"]}``. Filters match anomaly dimensions or correlated tags.
        :type filter: str, optional
        :param min_anomalous_threshold: Minimum absolute anomalous cost change to include. Numeric value; defaults to ``1``.
        :type min_anomalous_threshold: str, optional
        :param min_cost_threshold: Minimum absolute actual cost to include. Numeric value; defaults to ``0``.
        :type min_cost_threshold: str, optional
        :param dismissal_cause: Filter by resolution state. Use ``none`` for unresolved anomalies, ``all`` or ``*`` for resolved anomalies, or a comma-separated list of causes.
        :type dismissal_cause: str, optional
        :param order_by: Sort field. One of ``start_date`` , ``end_date`` , ``duration`` , ``max_cost`` , ``anomalous_cost`` , or ``dismissal_date``. Defaults to ``anomalous_cost``.
        :type order_by: str, optional
        :param order: Sort direction. One of ``asc`` or ``desc``. Defaults to ``desc``.
        :type order: str, optional
        :param limit: Maximum number of anomalies to return. Defaults to ``200``.
        :type limit: int, optional
        :param offset: Pagination offset. Defaults to ``0``.
        :type offset: int, optional
        :param provider_ids: Optional repeated cloud or SaaS provider filters, such as ``aws`` , ``gcp`` , ``azure`` , ``Oracle`` , ``datadog`` , ``OpenAI`` , or ``Anthropic``.
        :type provider_ids: [str], optional
        :rtype: CostAnomaliesResponse
        """
        kwargs: Dict[str, Any] = {}
        if start is not unset:
            kwargs["start"] = start

        if end is not unset:
            kwargs["end"] = end

        if filter is not unset:
            kwargs["filter"] = filter

        if min_anomalous_threshold is not unset:
            kwargs["min_anomalous_threshold"] = min_anomalous_threshold

        if min_cost_threshold is not unset:
            kwargs["min_cost_threshold"] = min_cost_threshold

        if dismissal_cause is not unset:
            kwargs["dismissal_cause"] = dismissal_cause

        if order_by is not unset:
            kwargs["order_by"] = order_by

        if order is not unset:
            kwargs["order"] = order

        if limit is not unset:
            kwargs["limit"] = limit

        if offset is not unset:
            kwargs["offset"] = offset

        if provider_ids is not unset:
            kwargs["provider_ids"] = provider_ids

        return self._list_cost_anomalies_endpoint.call_with_http_info(**kwargs)

    def list_cost_awscur_configs(
        self,
    ) -> AwsCURConfigsResponse:
        """List Cloud Cost Management AWS CUR configs.

        List the AWS CUR configs.

        :rtype: AwsCURConfigsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_cost_awscur_configs_endpoint.call_with_http_info(**kwargs)

    def list_cost_azure_uc_configs(
        self,
    ) -> AzureUCConfigsResponse:
        """List Cloud Cost Management Azure configs.

        List the Azure configs.

        :rtype: AzureUCConfigsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_cost_azure_uc_configs_endpoint.call_with_http_info(**kwargs)

    def list_cost_cloud_accounts_v2(
        self,
        *,
        filter_cloud: Union[str, UnsetType] = unset,
    ) -> CloudCostAccountsResponse:
        """List Cloud Cost Management cloud accounts.

        List the OCI and AWS CUR 2.0 cloud accounts for your organization, including account IDs, status, and validation errors.
        Use ``filter[cloud]=oci`` or ``filter[cloud]=aws_cur2`` to return a single cloud. When omitted or empty, both clouds are returned.
        AWS CUR 1.0, Azure, and GCP accounts are available through their dedicated configuration endpoints.
        Archived accounts are excluded. The response contains all matching accounts and is not paginated.

        This endpoint replaces ``GET /api/v2/cost/oci_config``. To migrate, use ``filter[cloud]=oci`` and update clients to accept
        the ``cloud_account`` resource type instead of ``oci_config``. Account IDs and the existing attributes are preserved;
        each account also includes the ``cloud`` attribute.

        :param filter_cloud: Filter by cloud, either ``oci`` or ``aws_cur2`` (case insensitive). Omit or leave empty to return both.
        :type filter_cloud: str, optional
        :rtype: CloudCostAccountsResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_cloud is not unset:
            kwargs["filter_cloud"] = filter_cloud

        return self._list_cost_cloud_accounts_v2_endpoint.call_with_http_info(**kwargs)

    def list_cost_gcp_usage_cost_configs(
        self,
    ) -> GCPUsageCostConfigsResponse:
        """List Google Cloud Usage Cost configs.

        List the Google Cloud Usage Cost configs.

        :rtype: GCPUsageCostConfigsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_cost_gcp_usage_cost_configs_endpoint.call_with_http_info(**kwargs)

    def list_cost_oci_configs(
        self,
    ) -> OCIConfigsResponse:
        """List Cloud Cost Management OCI configs. **Deprecated**.

        **Note** : This endpoint is deprecated. Use `List Cloud Cost Management cloud accounts <https://docs.datadoghq.com/api/latest/cloud-cost-management/#list-cloud-cost-management-cloud-accounts>`_
        with ``filter[cloud]=oci`` instead. Update clients to accept the ``cloud_account`` resource type instead of ``oci_config``.
        Account IDs and the existing attributes are preserved; each account also includes the ``cloud`` attribute.

        List the OCI configs.

        :rtype: OCIConfigsResponse
        """
        kwargs: Dict[str, Any] = {}
        warnings.warn("list_cost_oci_configs is deprecated", DeprecationWarning, stacklevel=2)
        return self._list_cost_oci_configs_endpoint.call_with_http_info(**kwargs)

    def list_cost_tag_descriptions(
        self,
        *,
        filter_cloud: Union[str, UnsetType] = unset,
    ) -> CostTagDescriptionsResponse:
        """List Cloud Cost Management tag descriptions.

        List Cloud Cost Management tag key descriptions for the organization. Use ``filter[cloud]`` to scope the result to a single cloud provider; when omitted, both cross-cloud defaults and cloud-specific descriptions are returned.

        :param filter_cloud: Filter descriptions to a specific cloud provider (for example, ``aws`` ). Omit to return descriptions across all clouds.
        :type filter_cloud: str, optional
        :rtype: CostTagDescriptionsResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_cloud is not unset:
            kwargs["filter_cloud"] = filter_cloud

        return self._list_cost_tag_descriptions_endpoint.call_with_http_info(**kwargs)

    def list_cost_tag_keys(
        self,
        *,
        filter_metric: Union[str, UnsetType] = unset,
        filter_tags: Union[List[str], UnsetType] = unset,
    ) -> CostTagKeysResponse:
        """List Cloud Cost Management tag keys.

        List Cloud Cost Management tag keys.

        :param filter_metric: The Cloud Cost Management metric to scope the tag keys to. When omitted, returns tag keys across all metrics.
        :type filter_metric: str, optional
        :param filter_tags: Filter to return only tag keys that appear with the given ``key:value`` tag values. For example, ``filter[tags]=providername:aws`` returns tag keys found on the same cost data, such as ``is_aws_ec2_compute`` and ``aws_instance_type``.
        :type filter_tags: [str], optional
        :rtype: CostTagKeysResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_metric is not unset:
            kwargs["filter_metric"] = filter_metric

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        return self._list_cost_tag_keys_endpoint.call_with_http_info(**kwargs)

    def list_cost_tag_key_sources(
        self,
        filter_month: str,
        *,
        filter_provider: Union[str, UnsetType] = unset,
        filter_metric: Union[str, UnsetType] = unset,
    ) -> CostTagKeySourcesResponse:
        """List Cloud Cost Management tag sources.

        List Cloud Cost Management tag keys observed for the requested period, along with the origin sources that produced them (for example, ``aws-user-defined`` , ``custom`` ).

        :param filter_month: The month to scope the query to, in ``YYYY-MM`` format.
        :type filter_month: str
        :param filter_provider: Filter results to a specific provider. Common cloud values are ``aws`` , ``azure`` , ``gcp`` , ``Oracle`` (OCI), and ``custom``. SaaS billing integrations (for example, ``Snowflake`` , ``MongoDB`` , ``Databricks`` ) are also accepted using their display-name string. Values are case-sensitive.
        :type filter_provider: str, optional
        :param filter_metric: Filter results to tag keys that have data for a specific Cloud Cost Management metric (for example, ``aws.cost.net.amortized`` ). When omitted, all tag keys for the requested period are returned.
        :type filter_metric: str, optional
        :rtype: CostTagKeySourcesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["filter_month"] = filter_month

        if filter_provider is not unset:
            kwargs["filter_provider"] = filter_provider

        if filter_metric is not unset:
            kwargs["filter_metric"] = filter_metric

        return self._list_cost_tag_key_sources_endpoint.call_with_http_info(**kwargs)

    def list_cost_tag_metadata(
        self,
        filter_month: str,
        *,
        filter_provider: Union[str, UnsetType] = unset,
        filter_metric: Union[str, UnsetType] = unset,
        filter_tag_key: Union[str, UnsetType] = unset,
        filter_daily: Union[CostTagMetadataDailyFilter, UnsetType] = unset,
    ) -> CostTagKeyMetadataResponse:
        """List Cloud Cost Management tag key metadata.

        List Cloud Cost Management tag key metadata, including row counts, cost covered, cardinality, and a sample of top tag values per cloud account. Use ``filter[daily]=true`` to return daily rows instead of the default monthly roll-up.

        :param filter_month: The month to scope the query to, in ``YYYY-MM`` format.
        :type filter_month: str
        :param filter_provider: Filter results to a specific provider. Common cloud values are ``aws`` , ``azure`` , ``gcp`` , ``Oracle`` (OCI), and ``custom``. SaaS billing integrations (for example, ``Snowflake`` , ``MongoDB`` , ``Databricks`` ) are also accepted using their display-name string. Values are case-sensitive.
        :type filter_provider: str, optional
        :param filter_metric: Filter results to a specific Cloud Cost Management metric (for example, ``aws.cost.net.amortized`` ). When omitted, every available metric for the requested period is returned.
        :type filter_metric: str, optional
        :param filter_tag_key: Restrict results to a single tag key.
        :type filter_tag_key: str, optional
        :param filter_daily: When ``true`` , return one row per day with the day in the ``date`` attribute. Defaults to the monthly roll-up when omitted.
        :type filter_daily: CostTagMetadataDailyFilter, optional
        :rtype: CostTagKeyMetadataResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["filter_month"] = filter_month

        if filter_provider is not unset:
            kwargs["filter_provider"] = filter_provider

        if filter_metric is not unset:
            kwargs["filter_metric"] = filter_metric

        if filter_tag_key is not unset:
            kwargs["filter_tag_key"] = filter_tag_key

        if filter_daily is not unset:
            kwargs["filter_daily"] = filter_daily

        return self._list_cost_tag_metadata_endpoint.call_with_http_info(**kwargs)

    def list_cost_tag_metadata_metrics(
        self,
        filter_month: str,
        *,
        filter_provider: Union[str, UnsetType] = unset,
    ) -> CostMetricsResponse:
        """List available Cloud Cost Management metrics.

        List Cloud Cost Management metrics that have data for the requested period.

        :param filter_month: The month to scope the query to, in ``YYYY-MM`` format.
        :type filter_month: str
        :param filter_provider: Filter results to a specific provider. Common cloud values are ``aws`` , ``azure`` , ``gcp`` , ``Oracle`` (OCI), and ``custom``. SaaS billing integrations (for example, ``Snowflake`` , ``MongoDB`` , ``Databricks`` ) are also accepted using their display-name string. Values are case-sensitive.
        :type filter_provider: str, optional
        :rtype: CostMetricsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["filter_month"] = filter_month

        if filter_provider is not unset:
            kwargs["filter_provider"] = filter_provider

        return self._list_cost_tag_metadata_metrics_endpoint.call_with_http_info(**kwargs)

    def list_cost_tag_metadata_months(
        self,
        filter_provider: str,
    ) -> CostTagMetadataMonthsResponse:
        """List Cloud Cost Management tag metadata months.

        List months that have Cloud Cost Management tag metadata for a given provider,
        ordered most-recent first. The response is capped at 36 months.

        :param filter_provider: Provider to scope the query to. Use the value of the ``providername`` tag in CCM
            (for example, ``aws`` , ``azure`` , ``gcp`` , ``Oracle`` , ``Confluent Cloud`` , ``Snowflake`` ).
            For costs uploaded through the Custom Costs API, use ``custom``.
            Values are case-sensitive.
        :type filter_provider: str
        :rtype: CostTagMetadataMonthsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["filter_provider"] = filter_provider

        return self._list_cost_tag_metadata_months_endpoint.call_with_http_info(**kwargs)

    def list_cost_tag_metadata_orchestrators(
        self,
        filter_month: str,
        *,
        filter_provider: Union[str, UnsetType] = unset,
    ) -> CostOrchestratorsResponse:
        """List Cloud Cost Management orchestrators.

        List container orchestrators (for example, ``kubernetes`` , ``ecs`` ) detected in Cloud Cost Management data for the requested period.

        :param filter_month: The month to scope the query to, in ``YYYY-MM`` format.
        :type filter_month: str
        :param filter_provider: Filter results to a specific provider. Common cloud values are ``aws`` , ``azure`` , ``gcp`` , ``Oracle`` (OCI), and ``custom``. SaaS billing integrations (for example, ``Snowflake`` , ``MongoDB`` , ``Databricks`` ) are also accepted using their display-name string. Values are case-sensitive.
        :type filter_provider: str, optional
        :rtype: CostOrchestratorsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["filter_month"] = filter_month

        if filter_provider is not unset:
            kwargs["filter_provider"] = filter_provider

        return self._list_cost_tag_metadata_orchestrators_endpoint.call_with_http_info(**kwargs)

    def list_cost_tags(
        self,
        *,
        filter_metric: Union[str, UnsetType] = unset,
        filter_match: Union[str, UnsetType] = unset,
        filter_tags: Union[List[str], UnsetType] = unset,
        filter_tag_keys: Union[List[str], UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> CostTagsResponse:
        """List Cloud Cost Management tags.

        List Cloud Cost Management tags for a given metric.

        :param filter_metric: The Cloud Cost Management metric to scope the tags to. When omitted, returns tags across all metrics.
        :type filter_metric: str, optional
        :param filter_match: A substring used to filter the returned tags by name.
        :type filter_match: str, optional
        :param filter_tags: Filter to return only tags that appear with the given ``key:value`` tag values. For example, ``filter[tags]=providername:aws`` returns tags found on the same cost data, such as ``aws_instance_type:t3.micro`` and ``aws_instance_type:m5.large``.
        :type filter_tags: [str], optional
        :param filter_tag_keys: Restrict the returned tags to those whose key matches one of the given tag keys.
        :type filter_tag_keys: [str], optional
        :param page_size: Controls the size of the internal tag search scope. This does **not** restrict the number of tags returned in the response. Defaults to 50, maximum 10000.
        :type page_size: int, optional
        :rtype: CostTagsResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_metric is not unset:
            kwargs["filter_metric"] = filter_metric

        if filter_match is not unset:
            kwargs["filter_match"] = filter_match

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_tag_keys is not unset:
            kwargs["filter_tag_keys"] = filter_tag_keys

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._list_cost_tags_endpoint.call_with_http_info(**kwargs)

    def list_custom_allocation_rules(
        self,
    ) -> ArbitraryRuleResponseArray:
        """List custom allocation rules.

        List all custom allocation rules - Retrieve a list of all custom allocation rules for the organization

        :rtype: ArbitraryRuleResponseArray
        """
        kwargs: Dict[str, Any] = {}
        return self._list_custom_allocation_rules_endpoint.call_with_http_info(**kwargs)

    def list_custom_allocation_rules_status(
        self,
    ) -> ArbitraryRuleStatusResponseArray:
        """List custom allocation rule statuses.

        List the processing status of all custom allocation rules. Returns only the ID and processing status for each rule.

        :rtype: ArbitraryRuleStatusResponseArray
        """
        kwargs: Dict[str, Any] = {}
        return self._list_custom_allocation_rules_status_endpoint.call_with_http_info(**kwargs)

    def list_custom_costs_files(
        self,
        *,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        filter_status: Union[str, UnsetType] = unset,
        filter_name: Union[str, UnsetType] = unset,
        filter_provider: Union[List[str], UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
    ) -> CustomCostsFileListResponse:
        """List Custom Costs files.

        List the Custom Costs files.

        :param page_number: Page number for pagination
        :type page_number: int, optional
        :param page_size: Page size for pagination
        :type page_size: int, optional
        :param filter_status: Filter by file status
        :type filter_status: str, optional
        :param filter_name: Filter files by name with case-insensitive substring matching.
        :type filter_name: str, optional
        :param filter_provider: Filter by provider.
        :type filter_provider: [str], optional
        :param sort: Sort key with optional descending prefix
        :type sort: str, optional
        :rtype: CustomCostsFileListResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if filter_name is not unset:
            kwargs["filter_name"] = filter_name

        if filter_provider is not unset:
            kwargs["filter_provider"] = filter_provider

        if sort is not unset:
            kwargs["sort"] = sort

        return self._list_custom_costs_files_endpoint.call_with_http_info(**kwargs)

    def list_tag_pipelines_rulesets(
        self,
    ) -> RulesetRespArray:
        """List tag pipeline rulesets.

        List all tag pipeline rulesets - Retrieve a list of all tag pipeline rulesets for the organization

        :rtype: RulesetRespArray
        """
        kwargs: Dict[str, Any] = {}
        return self._list_tag_pipelines_rulesets_endpoint.call_with_http_info(**kwargs)

    def list_tag_pipelines_rulesets_status(
        self,
    ) -> RulesetStatusRespArray:
        """List tag pipeline ruleset statuses.

        List the processing status of all tag pipeline rulesets. Returns only the ID and processing status for each ruleset.

        :rtype: RulesetStatusRespArray
        """
        kwargs: Dict[str, Any] = {}
        return self._list_tag_pipelines_rulesets_status_endpoint.call_with_http_info(**kwargs)

    def list_unit_costs(
        self,
    ) -> UnitCostsResponse:
        """List unit costs.

        List the ROI metrics (unit costs) for the authenticated organization.

        :rtype: UnitCostsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_unit_costs_endpoint.call_with_http_info(**kwargs)

    def reorder_custom_allocation_rules(
        self,
        body: ReorderRuleResourceArray,
    ) -> None:
        """Reorder custom allocation rules.

        Reorder custom allocation rules - Change the execution order of custom allocation rules.

        **Important** : You must provide the **complete list** of all rule IDs in the desired execution order. The API will reorder ALL rules according to the provided sequence.

        Rules are executed in the order specified, with lower indices (earlier in the array) having higher priority.

        **Example** : If you have rules with IDs [123, 456, 789] and want to change order from 123→456→789 to 456→123→789, send: [{"id": "456"}, {"id": "123"}, {"id": "789"}]

        :type body: ReorderRuleResourceArray
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_custom_allocation_rules_endpoint.call_with_http_info(**kwargs)

    def reorder_tag_pipelines_rulesets(
        self,
        body: ReorderRulesetResourceArray,
    ) -> None:
        """Reorder tag pipeline rulesets.

        Reorder tag pipeline rulesets - Change the execution order of tag pipeline rulesets

        :type body: ReorderRulesetResourceArray
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_tag_pipelines_rulesets_endpoint.call_with_http_info(**kwargs)

    def search_cost_recommendations(
        self,
        body: RecommendationsFilterRequest,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_token: Union[str, UnsetType] = unset,
    ) -> CostRecommendationArray:
        """Search cost recommendations.

        List cost recommendations matching a filter, with pagination and sorting.

        Recommendations are generated once a day for each organization. Each run, called a generation,
        is a complete snapshot of the organization's recommendations, and all of its events carry the
        time of the run. The request reads the events with ``from`` <= timestamp < ``to`` (returned in
        ``meta.window`` ). Any 24-hour range holds exactly one generation, so the default range, the last
        24 hours, returns the current recommendations. A longer range returns every generation in it:
        each recommendation appears once per generation, and each row's ``timestamp`` is the time of its
        generation. For example, to get a resource's recommendation history, filter on
        ``@dd_resource_key:<key>`` , set ``from`` to ``now-30d`` , and sort by ``timestamp`` in ascending order.
        Leave out ``from`` and ``to`` to get only the current recommendations.

        In ``filter`` , ``sort`` , and ``projection`` , ``@a.b`` refers to the recommendation attribute ``a.b`` , which
        ``projection`` returns in ``custom.a.b`` , and a bare ``a`` refers to the tag ``a`` , which ``projection``
        returns in ``tag.a``.

        Each result's ``custom`` always holds ``code_location.file_path`` , the file that defines the resource
        when it is known, and in ``actions`` every action's ``recommender.id`` and its work item's ``id`` ,
        ``key`` , and ``status`` under ``ccm_work_item``. They are at the same paths as the filter attributes
        ``@code_location.file_path`` , ``@actions.recommender.id`` , and ``@actions.ccm_work_item.*``. For example,
        ``@actions.ccm_work_item.status:"In Progress"`` matches a recommendation when any of its actions
        has a work item in progress.

        Savings and costs are daily amounts in the organization's Cloud Cost Management display currency,
        the same amounts as the ``@potential_daily_savings`` and ``@daily_cost`` attributes and the monetary
        computes of ``AggregateCostRecommendations``. Multiply them by 30 for a monthly amount or by 365 for
        a yearly amount.

        Status is live when the time range holds only the latest generation, as the default range does:
        the ``status`` attribute, ``view`` , and a projected ``@status`` include dismissals and work item
        changes made in the last few minutes, which the ``@status`` attribute can take up to about
        3 minutes to reflect. Otherwise, for any range that includes an older generation (even one alone),
        every row, including those of the latest generation, is returned as stored: ``status`` , a projected
        ``@status`` , and ``view`` use the stored status. Projected ``@actions.ccm_work_item.*`` fields follow
        the same rule, but ``filter`` always matches the stored values: right after a work item changes, a
        filter on ``@status`` or ``@actions.ccm_work_item.*`` can match or miss a recommendation according to
        its previous values for up to about 3 minutes.

        To get the next page, send the same request with ``page[token]`` set to ``meta.page.next_page_token``.
        With absolute ``from`` and ``to`` , the pages are stable. Without them, or with relative times such as
        ``now-7d`` , the time range moves with the current time, so a paging loop that runs while a
        generation enters or leaves the range can skip or repeat rows.

        :type body: RecommendationsFilterRequest
        :param page_size: Number of results per page, from 1 to 5000. Defaults to 50.
        :type page_size: int, optional
        :param page_token: Pagination token from a previous response.
        :type page_token: str, optional
        :rtype: CostRecommendationArray
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_token is not unset:
            kwargs["page_token"] = page_token

        kwargs["body"] = body

        return self._search_cost_recommendations_endpoint.call_with_http_info(**kwargs)

    def search_cost_recommendations_with_pagination(
        self,
        body: RecommendationsFilterRequest,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_token: Union[str, UnsetType] = unset,
    ) -> collections.abc.Iterable[CostRecommendationData]:
        """Search cost recommendations.

        Provide a paginated version of :meth:`search_cost_recommendations`, returning all items.

        :type body: RecommendationsFilterRequest
        :param page_size: Number of results per page, from 1 to 5000. Defaults to 50.
        :type page_size: int, optional
        :param page_token: Pagination token from a previous response.
        :type page_token: str, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[CostRecommendationData]
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_token is not unset:
            kwargs["page_token"] = page_token

        kwargs["body"] = body

        local_page_size = get_attribute_from_path(kwargs, "page_size", 50)
        endpoint = self._search_cost_recommendations_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "page_token",
            "cursor_path": "meta.page.next_page_token",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def update_cost_account_filters(
        self,
        cloud_account_id: int,
        body: AccountFiltersPatchRequest,
    ) -> AccountFiltersResponse:
        """Update account filters.

        Update the account filters for a cloud account (AWS CUR 1.0/2.0, OCI, and other clouds).

        :param cloud_account_id: Cloud Account id.
        :type cloud_account_id: int
        :type body: AccountFiltersPatchRequest
        :rtype: AccountFiltersResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["cloud_account_id"] = cloud_account_id

        kwargs["body"] = body

        return self._update_cost_account_filters_endpoint.call_with_http_info(**kwargs)

    def update_cost_awscur_config(
        self,
        cloud_account_id: int,
        body: AwsCURConfigPatchRequest,
    ) -> AwsCURConfigsResponse:
        """Update Cloud Cost Management AWS CUR config.

        Update the status (active/archived) and/or account filtering configuration of an AWS CUR config.

        :param cloud_account_id: Cloud Account id.
        :type cloud_account_id: int
        :type body: AwsCURConfigPatchRequest
        :rtype: AwsCURConfigsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["cloud_account_id"] = cloud_account_id

        kwargs["body"] = body

        return self._update_cost_awscur_config_endpoint.call_with_http_info(**kwargs)

    def update_cost_azure_uc_configs(
        self,
        cloud_account_id: int,
        body: AzureUCConfigPatchRequest,
    ) -> AzureUCConfigPairsResponse:
        """Update Cloud Cost Management Azure config.

        Update the status of an  Azure config (active/archived).

        :param cloud_account_id: Cloud Account id.
        :type cloud_account_id: int
        :type body: AzureUCConfigPatchRequest
        :rtype: AzureUCConfigPairsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["cloud_account_id"] = cloud_account_id

        kwargs["body"] = body

        return self._update_cost_azure_uc_configs_endpoint.call_with_http_info(**kwargs)

    def update_cost_gcp_usage_cost_config(
        self,
        cloud_account_id: int,
        body: GCPUsageCostConfigPatchRequest,
    ) -> GCPUsageCostConfigResponse:
        """Update Google Cloud Usage Cost config.

        Update the status of a Google Cloud Usage Cost config (active or archived), or its committed use discount (CUD) metadata export. To set CUD metadata, send ``cud_metadata_config`` with ``is_enabled: true``. To turn the CUD metadata export off, send an empty ``cud_metadata_config`` object with ``is_enabled: true``. A CUD metadata update does not change the account status. ``cud_metadata_config`` is not available on the Government sites (US1-FED and US2-FED).

        :param cloud_account_id: Cloud Account id.
        :type cloud_account_id: int
        :type body: GCPUsageCostConfigPatchRequest
        :rtype: GCPUsageCostConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["cloud_account_id"] = cloud_account_id

        kwargs["body"] = body

        return self._update_cost_gcp_usage_cost_config_endpoint.call_with_http_info(**kwargs)

    def update_custom_allocation_rule(
        self,
        rule_id: int,
        body: ArbitraryCostUpsertRequest,
    ) -> ArbitraryRuleResponse:
        """Update custom allocation rule.

        Update an existing custom allocation rule with new filters and allocation strategy.

        **Strategy Methods:**

        * **PROPORTIONAL/EVEN** : Allocates costs proportionally/evenly based on existing costs. Requires: granularity, allocated_by_tag_keys. Optional: based_on_costs, allocated_by_filters, evaluate_grouped_by_tag_keys, evaluate_grouped_by_filters.
        * **PROPORTIONAL_TIMESERIES/EVEN_TIMESERIES** : Allocates based on timeseries data. Requires: granularity, based_on_timeseries. Optional: evaluate_grouped_by_tag_keys.
        * **PERCENT** : Allocates fixed percentages to specific tags. Requires: allocated_by (array of percentage allocations).
        * **USAGE_METRIC** : Allocates based on usage metrics (implementation varies).

        **Filter Conditions:**

        * Use **value** for single-value conditions: "is", "is not", "contains", "=", "!=", "like", "not like"
        * Use **values** for multi-value conditions: "in", "not in"
        * Cannot use both value and values simultaneously.

        **Supported operators** : is, is not, contains, in, not in, =, !=, like, not like

        :param rule_id: The unique identifier of the custom allocation rule
        :type rule_id: int
        :type body: ArbitraryCostUpsertRequest
        :rtype: ArbitraryRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_custom_allocation_rule_endpoint.call_with_http_info(**kwargs)

    def update_custom_costs_file(
        self,
        file_id: str,
        body: CustomCostsFileUpdateRequest,
    ) -> CustomCostsFileUploadResponse:
        """Update Custom Costs file.

        Mark whether a Custom Costs file holds AI provider costs. Datadog then recomputes the costs for the months that the file covers.

        :param file_id: File ID.
        :type file_id: str
        :type body: CustomCostsFileUpdateRequest
        :rtype: CustomCostsFileUploadResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["file_id"] = file_id

        kwargs["body"] = body

        return self._update_custom_costs_file_endpoint.call_with_http_info(**kwargs)

    def update_tag_pipelines_ruleset(
        self,
        ruleset_id: str,
        body: UpdateRulesetRequest,
    ) -> RulesetResp:
        """Update tag pipeline ruleset.

        Update a tag pipeline ruleset - Update an existing tag pipeline ruleset with new rules and configuration

        :param ruleset_id: The unique identifier of the ruleset
        :type ruleset_id: str
        :type body: UpdateRulesetRequest
        :rtype: RulesetResp
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_id"] = ruleset_id

        kwargs["body"] = body

        return self._update_tag_pipelines_ruleset_endpoint.call_with_http_info(**kwargs)

    def update_unit_cost(
        self,
        unit_cost_id: UUID,
        body: UnitCostUpdateRequest,
    ) -> UnitCostResponse:
        """Update a unit cost.

        Replace an ROI metric (unit cost) with a new set of attributes.

        :param unit_cost_id: The UUID of the unit cost.
        :type unit_cost_id: UUID
        :type body: UnitCostUpdateRequest
        :rtype: UnitCostResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["unit_cost_id"] = unit_cost_id

        kwargs["body"] = body

        return self._update_unit_cost_endpoint.call_with_http_info(**kwargs)

    def upload_custom_costs_file(
        self,
        body: List[CustomCostsFileLineItem],
        *,
        ai_provider: Union[bool, UnsetType] = unset,
    ) -> CustomCostsFileUploadResponse:
        """Upload Custom Costs file.

        Upload a Custom Costs file.

        :type body: [CustomCostsFileLineItem]
        :param ai_provider: Whether the uploaded file contains the costs of an AI provider.
        :type ai_provider: bool, optional
        :rtype: CustomCostsFileUploadResponse
        """
        kwargs: Dict[str, Any] = {}
        if ai_provider is not unset:
            kwargs["ai_provider"] = ai_provider

        kwargs["body"] = body

        return self._upload_custom_costs_file_endpoint.call_with_http_info(**kwargs)

    def upsert_budget(
        self,
        body: BudgetWithEntries,
    ) -> BudgetWithEntries:
        """Create or update a budget.

        Create a new budget or update an existing one.

        :type body: BudgetWithEntries
        :rtype: BudgetWithEntries
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._upsert_budget_endpoint.call_with_http_info(**kwargs)

    def upsert_cost_tag_description_by_key(
        self,
        tag_key: str,
        body: CostTagDescriptionUpsertRequest,
    ) -> None:
        """Upsert a Cloud Cost Management tag description.

        Create or update a Cloud Cost Management tag key description. The new description and optional cloud scoping are supplied in the request body. Omit ``cloud`` to set a cross-cloud default for the tag key.

        :param tag_key: The tag key whose description is being upserted.
        :type tag_key: str
        :type body: CostTagDescriptionUpsertRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["tag_key"] = tag_key

        kwargs["body"] = body

        return self._upsert_cost_tag_description_by_key_endpoint.call_with_http_info(**kwargs)

    def upsert_custom_forecast(
        self,
        body: CustomForecastUpsertRequest,
    ) -> CustomForecastResponse:
        """Create or replace a budget's custom forecast.

        Create or replace the custom forecast for an existing budget.
        Pass an empty ``entries`` list to delete the custom forecast for the budget.

        :type body: CustomForecastUpsertRequest
        :rtype: CustomForecastResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._upsert_custom_forecast_endpoint.call_with_http_info(**kwargs)

    def validate_budget(
        self,
        body: BudgetValidationRequest,
    ) -> BudgetValidationResponse:
        """Validate budget.

        Validate a budget configuration without creating or modifying it

        :type body: BudgetValidationRequest
        :rtype: BudgetValidationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._validate_budget_endpoint.call_with_http_info(**kwargs)

    def validate_csv_budget(
        self,
    ) -> ValidationResponse:
        """Validate CSV budget.

        :rtype: ValidationResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._validate_csv_budget_endpoint.call_with_http_info(**kwargs)

    def validate_query(
        self,
        body: RulesValidateQueryRequest,
    ) -> RulesValidateQueryResponse:
        """Validate query.

        Validate a tag pipeline query - Validate the syntax and structure of a tag pipeline query

        :type body: RulesValidateQueryRequest
        :rtype: RulesValidateQueryResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._validate_query_endpoint.call_with_http_info(**kwargs)
