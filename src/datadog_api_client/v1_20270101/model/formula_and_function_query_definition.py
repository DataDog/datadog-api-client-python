# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class FormulaAndFunctionQueryDefinition(ModelComposed):
    def __init__(self, **kwargs):
        """
        Formula And Function Query Definition.

        :param aggregator: Formula And Function Metric Aggregation.
        :type aggregator: FormulaAndFunctionMetricAggregation, optional

        :param byoc_cluster: Identifier of the BYOC (Bring Your Own Cloud) data plane to route this query to.
            The value is a customer-defined data plane ID (e.g. `'dp-eu-central-1'`), sourced from
            `GET /api/v2/byoc/dataplanes`. When undefined, the query is served by Datadog's default storage.
        :type byoc_cluster: str, optional

        :param cross_org_uuids: UUIDs of orgs to query, used when querying a different org than the one doing the querying (cross-org queries)
        :type cross_org_uuids: [str], optional

        :param data_source: Formula And Function Metric Data Source.
        :type data_source: FormulaAndFunctionMetricDataSource

        :param name: Name of the query for use in formulas.
        :type name: str

        :param query: Query.
        :type query: str

        :param semantic_mode: Semantic mode for metrics queries.
            - `native`: Only include data matching the metric name specified in the query.
            - `combined`: Include data for the named metric as well as equivalent metrics from other naming schemes (such as OpenTelemetry).
        :type semantic_mode: FormulaAndFunctionMetricSemanticMode, optional

        :param calculated_fields: Calculated fields derived from event attributes.
        :type calculated_fields: [EventsCalculatedField], optional

        :param compute: Formula And Function Event Query Definition Compute.
        :type compute: FormulaAndFunctionEventQueryDefinitionCompute

        :param extractions: Extractions.
        :type extractions: [EventsDataExtraction], optional

        :param group_by: Formula And Function Event Query Group By Config.
        :type group_by: FormulaAndFunctionEventQueryGroupByConfig, optional

        :param indexes: An array of index names to query in the stream. Omit or use `[]` to query all indexes at once.
        :type indexes: [str], optional

        :param search: Search query configuration for events-platform queries.
        :type search: FormulaAndFunctionEventQueryDefinitionSearch, optional

        :param storage: Storage Type.
        :type storage: StorageType, optional

        :param is_normalized_cpu: Is normalized cpu.
        :type is_normalized_cpu: bool, optional

        :param limit: Limit.
        :type limit: float, optional

        :param metric: Metric.
        :type metric: str

        :param query_filter: Search string, uses the events-platform search grammar to match process / container data tags or process names
        :type query_filter: str, optional

        :param sort: Query Sort Order.
        :type sort: QuerySortOrder, optional

        :param tag_filters: Tag filters.
        :type tag_filters: [str], optional

        :param text_filter: Text filter.
        :type text_filter: str, optional

        :param env: Environment name.
        :type env: str

        :param is_upstream: Is upstream.
        :type is_upstream: bool, optional

        :param operation_name: Operation name.
        :type operation_name: str

        :param primary_tag_name: Primary tag name.
        :type primary_tag_name: str, optional

        :param primary_tag_value: Primary tag value.
        :type primary_tag_value: str, optional

        :param resource_name: Resource name.
        :type resource_name: str

        :param service: APM service name.
        :type service: str

        :param stat: Apm Dependency Stat.
        :type stat: ApmDependencyStat

        :param peer_service: Peer.service.
        :type peer_service: str, optional

        :param version: Version.
        :type version: str, optional

        :param operation_mode: optional operation mode field if we want to aggregate across operation names
        :type operation_mode: str, optional

        :param peer_tags: tags to query for a specific downstream entity (peer.service, peer.db_instance, peer.s3, peer.s3.bucket, etc.)
        :type peer_tags: [str], optional

        :param resource_hash: Resource hash.
        :type resource_hash: str, optional

        :param span_kind: OpenTelemetry/APM span kind value (`consumer`, `server`, `client`, `producer`, or `internal`).
        :type span_kind: SpanKind, optional

        :param additional_query_filters: Additional query filters.
        :type additional_query_filters: str, optional

        :param apply_corrections: option to enable or disable corrections. Default is enabled
        :type apply_corrections: bool, optional

        :param group_mode: Slo Group Mode.
        :type group_mode: SloGroupMode

        :param measure: Which kind of measurement to compute for the SLO over time.
            Each of these is a different way of understanding the status of the SLO history
        :type measure: SloMeasure

        :param slo_id: Slo id.
        :type slo_id: str

        :param slo_query_type: Slo Query Type.
        :type slo_query_type: SloQueryType

        :param slo_time_window: Time window over which to evaluate the SLO to get its value.
            Note that this isn't the same as the time window for the graph; this means that for each data point in the SLO history, the SLO is evaluated for the time range ending at the time of the data point
        :type slo_time_window: SloTimeWindow, optional

        :param exclude_anonymous_traffic: Whether to exclude anonymous traffic.
        :type exclude_anonymous_traffic: bool, optional

        :param base_query: Query the events platform for a list of events - also supports optional aggregations
        :type base_query: CompositeEventsPlatformQuery

        :param filter_query: Queries which can be used within the composite queries API as sub-queries
            These can be used as the right side of a joined query
            For example, a filter_query or an augment_query
        :type filter_query: CompositeSourceSubQuery

        :param filters: Filters.
        :type filters: [FilteredQueryFilterItem]

        :param augment_query: Queries which can be used within the composite queries API as sub-queries
            These can be used as the right side of a joined query
            For example, a filter_query or an augment_query
        :type augment_query: CompositeSourceSubQuery

        :param join_condition: Join condition for an augmented dataset query.
        :type join_condition: AugmentedQueryJoinCondition

        :param segment_query: Reference to a Product Analytics segment by ID.
        :type segment_query: SegmentQueryRef

        :param dataset_id: An opaque id allowing the BE to retrieve the provider id and the dataset id internal to the provider in order to run the query.
        :type dataset_id: str

        :param dataset_provider: Product page that published the dataset queried by a `DatasetListQuery`. `ddsql_query` is the only provider currently supported for host map widgets.
        :type dataset_provider: PublishedDatasetProvider

        :param time_column: The dataset column to use as the time dimension for time series queries
        :type time_column: str, optional

        :param table_name: Table name.
        :type table_name: str

        :param computation_scope: Defines the scope at which we compute the retention query
            This can be at the cohort (row) level, return period (column) level, or cell level.
        :type computation_scope: ComputationScope, optional

        :param sampling: Formula Retention Query Sampling.
        :type sampling: FormulaRetentionQuerySampling, optional

        :param anomaly_options: Formula Data Quality Metrics Query Anomaly Options.
        :type anomaly_options: FormulaDataQualityMetricsQueryAnomalyOptions, optional

        :param filter: Filter expression used to match data entities (for example, `entity_id:("abcd12345" OR "face67890")`).
        :type filter: str

        :param scope: Optional scoping expression to further filter metrics. Uses metrics filter syntax.
            This is useful when an entity has been configured to emit metrics with additional tags.
        :type scope: str, optional

        :param audience_filters: Audience Filters.
        :type audience_filters: AudienceFilters, optional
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
        from datadog_api_client.v1_20270101.model.formula_and_function_metric_query_definition import (
            FormulaAndFunctionMetricQueryDefinition,
        )
        from datadog_api_client.v1_20270101.model.formula_and_function_event_query_definition import (
            FormulaAndFunctionEventQueryDefinition,
        )
        from datadog_api_client.v1_20270101.model.formula_and_function_process_query_definition import (
            FormulaAndFunctionProcessQueryDefinition,
        )
        from datadog_api_client.v1_20270101.model.formula_apm_dependency_stats_query import (
            FormulaApmDependencyStatsQuery,
        )
        from datadog_api_client.v1_20270101.model.formula_apm_resource_stats_query import FormulaApmResourceStatsQuery
        from datadog_api_client.v1_20270101.model.formula_apm_metrics_query import FormulaApmMetricsQuery
        from datadog_api_client.v1_20270101.model.formula_incidents_query import FormulaIncidentsQuery
        from datadog_api_client.v1_20270101.model.formula_slo_query import FormulaSloQuery
        from datadog_api_client.v1_20270101.model.formula_case_query import FormulaCaseQuery
        from datadog_api_client.v1_20270101.model.formula_graph_query import FormulaGraphQuery
        from datadog_api_client.v1_20270101.model.formula_user_journey_query import FormulaUserJourneyQuery
        from datadog_api_client.v1_20270101.model.formula_dora_query import FormulaDoraQuery
        from datadog_api_client.v1_20270101.model.formula_change_tracking_query import FormulaChangeTrackingQuery
        from datadog_api_client.v1_20270101.model.formula_detection_rules_query import FormulaDetectionRulesQuery
        from datadog_api_client.v1_20270101.model.aggregate_filtered_query import AggregateFilteredQuery
        from datadog_api_client.v1_20270101.model.aggregate_augmented_query import AggregateAugmentedQuery
        from datadog_api_client.v1_20270101.model.aggregate_segment_query import AggregateSegmentQuery
        from datadog_api_client.v1_20270101.model.formula_dataset_query import FormulaDatasetQuery
        from datadog_api_client.v1_20270101.model.formula_managed_resource_query import FormulaManagedResourceQuery
        from datadog_api_client.v1_20270101.model.formula_reference_table_query import FormulaReferenceTableQuery
        from datadog_api_client.v1_20270101.model.formula_retention_query import FormulaRetentionQuery
        from datadog_api_client.v1_20270101.model.formula_data_quality_metrics_query import (
            FormulaDataQualityMetricsQuery,
        )
        from datadog_api_client.v1_20270101.model.formula_product_analytics_extended_query import (
            FormulaProductAnalyticsExtendedQuery,
        )

        return {
            "oneOf": [
                FormulaAndFunctionMetricQueryDefinition,
                FormulaAndFunctionEventQueryDefinition,
                FormulaAndFunctionProcessQueryDefinition,
                FormulaApmDependencyStatsQuery,
                FormulaApmResourceStatsQuery,
                FormulaApmMetricsQuery,
                FormulaIncidentsQuery,
                FormulaSloQuery,
                FormulaCaseQuery,
                FormulaGraphQuery,
                FormulaUserJourneyQuery,
                FormulaDoraQuery,
                FormulaChangeTrackingQuery,
                FormulaDetectionRulesQuery,
                AggregateFilteredQuery,
                AggregateAugmentedQuery,
                AggregateSegmentQuery,
                FormulaDatasetQuery,
                FormulaManagedResourceQuery,
                FormulaReferenceTableQuery,
                FormulaRetentionQuery,
                FormulaDataQualityMetricsQuery,
                FormulaProductAnalyticsExtendedQuery,
            ],
        }
