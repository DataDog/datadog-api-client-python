# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class FormulaAndFunctionQueryDefinition(ModelComposed):
    def __init__(self, **kwargs):
        """
        A formula and function query.

        :param aggregator: The aggregation methods available for metrics queries.
        :type aggregator: FormulaAndFunctionMetricAggregation, optional

        :param cross_org_uuids: The source organization UUID for cross organization queries. Feature in Private Beta.
        :type cross_org_uuids: [str], optional

        :param data_source: Data source for metrics queries.
        :type data_source: FormulaAndFunctionMetricDataSource

        :param name: Name of the query for use in formulas.
        :type name: str

        :param query: Metrics query definition.
        :type query: str

        :param semantic_mode: Semantic mode for metrics queries. This determines how metrics from different sources are combined or displayed.
        :type semantic_mode: FormulaAndFunctionMetricSemanticMode, optional

        :param compute: Compute options.
        :type compute: FormulaAndFunctionEventQueryDefinitionCompute

        :param group_by: Group by configuration for a formula and functions events query. Accepts either a list of facet objects or a flat object that specifies a list of facet fields.
        :type group_by: FormulaAndFunctionEventQueryGroupByConfig, optional

        :param indexes: An array of index names to query in the stream. Omit or use `[]` to query all indexes at once.
        :type indexes: [str], optional

        :param search: Search options.
        :type search: FormulaAndFunctionEventQueryDefinitionSearch, optional

        :param storage: Option for storage location. Feature in Private Beta.
        :type storage: str, optional

        :param is_normalized_cpu: Whether to normalize the CPU percentages.
        :type is_normalized_cpu: bool, optional

        :param limit: Number of hits to return.
        :type limit: int, optional

        :param metric: Process metric name.
        :type metric: str

        :param sort: Direction of sort.
        :type sort: QuerySortOrder, optional

        :param tag_filters: An array of tags to filter by.
        :type tag_filters: [str], optional

        :param text_filter: Text to use as filter.
        :type text_filter: str, optional

        :param env: APM environment.
        :type env: str

        :param is_upstream: Determines whether stats for upstream or downstream dependencies should be queried.
        :type is_upstream: bool, optional

        :param operation_name: Name of operation on service.
        :type operation_name: str

        :param primary_tag_name: The name of the second primary tag used within APM; required when `primary_tag_value` is specified. See https://docs.datadoghq.com/tracing/guide/setting_primary_tags_to_scope/#add-a-second-primary-tag-in-datadog.
        :type primary_tag_name: str, optional

        :param primary_tag_value: Filter APM data by the second primary tag. `primary_tag_name` must also be specified.
        :type primary_tag_value: str, optional

        :param resource_name: APM resource.
        :type resource_name: str

        :param service: APM service.
        :type service: str

        :param stat: APM statistic.
        :type stat: FormulaAndFunctionApmDependencyStatName

        :param operation_mode: Optional operation mode to aggregate across operation names.
        :type operation_mode: str, optional

        :param peer_tags: Tags to query for a specific downstream entity (peer.service, peer.db_instance, peer.s3, peer.s3.bucket, etc.).
        :type peer_tags: [str], optional

        :param query_filter: Additional filters for the query using metrics query syntax (e.g., env, primary_tag).
        :type query_filter: str, optional

        :param resource_hash: The hash of a specific resource to filter by.
        :type resource_hash: str, optional

        :param span_kind: Describes the relationship between the span, its parents, and its children in a trace.
        :type span_kind: FormulaAndFunctionApmMetricsSpanKind, optional

        :param additional_query_filters: Additional filters applied to the SLO query.
        :type additional_query_filters: str, optional

        :param group_mode: Group mode to query measures.
        :type group_mode: FormulaAndFunctionSLOGroupMode, optional

        :param measure: SLO measures queries.
        :type measure: FormulaAndFunctionSLOMeasure

        :param slo_id: ID of an SLO to query measures.
        :type slo_id: str

        :param slo_query_type: Name of the query for use in formulas.
        :type slo_query_type: FormulaAndFunctionSLOQueryType, optional

        :param audience_filters: Product Analytics/RUM audience filters.
        :type audience_filters: ProductAnalyticsAudienceFilters, optional
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client_dashboards.v1.model.formula_and_function_metric_query_definition import (
            FormulaAndFunctionMetricQueryDefinition,
        )
        from datadog_api_client_dashboards.v1.model.formula_and_function_event_query_definition import (
            FormulaAndFunctionEventQueryDefinition,
        )
        from datadog_api_client_dashboards.v1.model.formula_and_function_process_query_definition import (
            FormulaAndFunctionProcessQueryDefinition,
        )
        from datadog_api_client_dashboards.v1.model.formula_and_function_apm_dependency_stats_query_definition import (
            FormulaAndFunctionApmDependencyStatsQueryDefinition,
        )
        from datadog_api_client_dashboards.v1.model.formula_and_function_apm_resource_stats_query_definition import (
            FormulaAndFunctionApmResourceStatsQueryDefinition,
        )
        from datadog_api_client_dashboards.v1.model.formula_and_function_apm_metrics_query_definition import (
            FormulaAndFunctionApmMetricsQueryDefinition,
        )
        from datadog_api_client_dashboards.v1.model.formula_and_function_slo_query_definition import (
            FormulaAndFunctionSLOQueryDefinition,
        )
        from datadog_api_client_dashboards.v1.model.formula_and_function_cloud_cost_query_definition import (
            FormulaAndFunctionCloudCostQueryDefinition,
        )
        from datadog_api_client_dashboards.v1.model.formula_and_function_product_analytics_extended_query_definition import (
            FormulaAndFunctionProductAnalyticsExtendedQueryDefinition,
        )
        from datadog_api_client_dashboards.v1.model.formula_and_function_user_journey_query_definition import (
            FormulaAndFunctionUserJourneyQueryDefinition,
        )
        from datadog_api_client_dashboards.v1.model.formula_and_function_retention_query_definition import (
            FormulaAndFunctionRetentionQueryDefinition,
        )

        return {
            "oneOf": [
                FormulaAndFunctionMetricQueryDefinition,
                FormulaAndFunctionEventQueryDefinition,
                FormulaAndFunctionProcessQueryDefinition,
                FormulaAndFunctionApmDependencyStatsQueryDefinition,
                FormulaAndFunctionApmResourceStatsQueryDefinition,
                FormulaAndFunctionApmMetricsQueryDefinition,
                FormulaAndFunctionSLOQueryDefinition,
                FormulaAndFunctionCloudCostQueryDefinition,
                FormulaAndFunctionProductAnalyticsExtendedQueryDefinition,
                FormulaAndFunctionUserJourneyQueryDefinition,
                FormulaAndFunctionRetentionQueryDefinition,
            ],
        }
