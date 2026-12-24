# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class CompositeSourceBaseQuery(ModelComposed):
    def __init__(self, **kwargs):
        """
        Query types which can be used as base queries in the composite queries API
        These can be used as the left side of a joined query, which this API calls the base_query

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

        :param columns: Which columns to select from each event in the list or from the aggregation. The default when nothing is specified is 'SELECT *'
        :type columns: [ListColumn], optional

        :param compute: Aggregation computation configuration.
        :type compute: [AggregateCompute], optional

        :param compute_count: Compute count.
        :type compute_count: bool, optional

        :param group_by: Grouping rules for aggregating results.
        :type group_by: [FormulaAndFunctionEventQueryGroupBy], optional

        :param indexes: List of indexes to query.
        :type indexes: [str], optional

        :param search: Search query configuration for events-platform queries.
        :type search: FormulaAndFunctionEventQueryDefinitionSearch, optional

        :param storage: Storage Type.
        :type storage: StorageType, optional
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
        from datadog_api_client.v1_20270101.model.composite_events_platform_query_definition import (
            CompositeEventsPlatformQueryDefinition,
        )

        return {
            "oneOf": [
                FormulaAndFunctionMetricQueryDefinition,
                CompositeEventsPlatformQueryDefinition,
            ],
        }
