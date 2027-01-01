# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.composite_source_sub_query import CompositeSourceSubQuery
    from datadog_api_client.v1_20270101.model.composite_source_base_query import CompositeSourceBaseQuery
    from datadog_api_client.v1_20270101.model.composite_compute import CompositeCompute
    from datadog_api_client.v1_20270101.model.aggregate_augmented_query_data_source import (
        AggregateAugmentedQueryDataSource,
    )
    from datadog_api_client.v1_20270101.model.product_analytics_group_by import ProductAnalyticsGroupBy
    from datadog_api_client.v1_20270101.model.augmented_query_join_condition import AugmentedQueryJoinCondition
    from datadog_api_client.v1_20270101.model.composite_events_platform_sub_query_definition import (
        CompositeEventsPlatformSubQueryDefinition,
    )
    from datadog_api_client.v1_20270101.model.composite_referential_data_query import CompositeReferentialDataQuery
    from datadog_api_client.v1_20270101.model.composite_audience_filters_query import CompositeAudienceFiltersQuery
    from datadog_api_client.v1_20270101.model.formula_and_function_metric_query_definition import (
        FormulaAndFunctionMetricQueryDefinition,
    )
    from datadog_api_client.v1_20270101.model.composite_events_platform_query_definition import (
        CompositeEventsPlatformQueryDefinition,
    )


class AggregateAugmentedQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.composite_source_sub_query import CompositeSourceSubQuery
        from datadog_api_client.v1_20270101.model.composite_source_base_query import CompositeSourceBaseQuery
        from datadog_api_client.v1_20270101.model.composite_compute import CompositeCompute
        from datadog_api_client.v1_20270101.model.aggregate_augmented_query_data_source import (
            AggregateAugmentedQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.product_analytics_group_by import ProductAnalyticsGroupBy
        from datadog_api_client.v1_20270101.model.augmented_query_join_condition import AugmentedQueryJoinCondition

        return {
            "augment_query": (CompositeSourceSubQuery,),
            "base_query": (CompositeSourceBaseQuery,),
            "compute": ([CompositeCompute],),
            "data_source": (AggregateAugmentedQueryDataSource,),
            "group_by": ([ProductAnalyticsGroupBy],),
            "join_condition": (AugmentedQueryJoinCondition,),
            "name": (str,),
        }

    attribute_map = {
        "augment_query": "augment_query",
        "base_query": "base_query",
        "compute": "compute",
        "data_source": "data_source",
        "group_by": "group_by",
        "join_condition": "join_condition",
        "name": "name",
    }

    def __init__(
        self_,
        augment_query: Union[
            CompositeSourceSubQuery,
            CompositeEventsPlatformSubQueryDefinition,
            CompositeReferentialDataQuery,
            CompositeAudienceFiltersQuery,
        ],
        base_query: Union[
            CompositeSourceBaseQuery, FormulaAndFunctionMetricQueryDefinition, CompositeEventsPlatformQueryDefinition
        ],
        compute: List[CompositeCompute],
        data_source: AggregateAugmentedQueryDataSource,
        join_condition: AugmentedQueryJoinCondition,
        name: str,
        group_by: Union[List[ProductAnalyticsGroupBy], UnsetType] = unset,
        **kwargs,
    ):
        """
        Aggregate query results computed from augmenting a source query (base_query) using another query (augment_query)
        This query type represents performing a data join and then aggregating the results

        :param augment_query: Queries which can be used within the composite queries API as sub-queries
            These can be used as the right side of a joined query
            For example, a filter_query or an augment_query
        :type augment_query: CompositeSourceSubQuery

        :param base_query: Query types which can be used as base queries in the composite queries API
            These can be used as the left side of a joined query, which this API calls the base_query
        :type base_query: CompositeSourceBaseQuery

        :param compute: Aggregations to compute over the data results from the filtered list.
            This is a required field for aggregate queries.
        :type compute: [CompositeCompute]

        :param data_source: Data source for the query.
        :type data_source: AggregateAugmentedQueryDataSource

        :param group_by: How to group the results of the aggregate query
            undefined or empty array means no grouping
        :type group_by: [ProductAnalyticsGroupBy], optional

        :param join_condition: Join condition for an augmented dataset query.
        :type join_condition: AugmentedQueryJoinCondition

        :param name: Name.
        :type name: str
        """
        if group_by is not unset:
            kwargs["group_by"] = group_by
        super().__init__(kwargs)

        self_.augment_query = augment_query
        self_.base_query = base_query
        self_.compute = compute
        self_.data_source = data_source
        self_.join_condition = join_condition
        self_.name = name
