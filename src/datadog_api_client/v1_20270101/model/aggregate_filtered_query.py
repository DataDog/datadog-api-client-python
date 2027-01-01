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
    from datadog_api_client.v1_20270101.model.composite_events_platform_query import CompositeEventsPlatformQuery
    from datadog_api_client.v1_20270101.model.composite_compute import CompositeCompute
    from datadog_api_client.v1_20270101.model.aggregate_filtered_query_data_source import (
        AggregateFilteredQueryDataSource,
    )
    from datadog_api_client.v1_20270101.model.composite_source_sub_query import CompositeSourceSubQuery
    from datadog_api_client.v1_20270101.model.filtered_query_filter_item import FilteredQueryFilterItem
    from datadog_api_client.v1_20270101.model.product_analytics_group_by import ProductAnalyticsGroupBy
    from datadog_api_client.v1_20270101.model.composite_events_platform_sub_query_definition import (
        CompositeEventsPlatformSubQueryDefinition,
    )
    from datadog_api_client.v1_20270101.model.composite_referential_data_query import CompositeReferentialDataQuery
    from datadog_api_client.v1_20270101.model.composite_audience_filters_query import CompositeAudienceFiltersQuery


class AggregateFilteredQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.composite_events_platform_query import CompositeEventsPlatformQuery
        from datadog_api_client.v1_20270101.model.composite_compute import CompositeCompute
        from datadog_api_client.v1_20270101.model.aggregate_filtered_query_data_source import (
            AggregateFilteredQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.composite_source_sub_query import CompositeSourceSubQuery
        from datadog_api_client.v1_20270101.model.filtered_query_filter_item import FilteredQueryFilterItem
        from datadog_api_client.v1_20270101.model.product_analytics_group_by import ProductAnalyticsGroupBy

        return {
            "base_query": (CompositeEventsPlatformQuery,),
            "compute": ([CompositeCompute],),
            "data_source": (AggregateFilteredQueryDataSource,),
            "filter_query": (CompositeSourceSubQuery,),
            "filters": ([FilteredQueryFilterItem],),
            "group_by": ([ProductAnalyticsGroupBy],),
            "name": (str,),
        }

    attribute_map = {
        "base_query": "base_query",
        "compute": "compute",
        "data_source": "data_source",
        "filter_query": "filter_query",
        "filters": "filters",
        "group_by": "group_by",
        "name": "name",
    }

    def __init__(
        self_,
        base_query: CompositeEventsPlatformQuery,
        compute: List[CompositeCompute],
        data_source: AggregateFilteredQueryDataSource,
        filter_query: Union[
            CompositeSourceSubQuery,
            CompositeEventsPlatformSubQueryDefinition,
            CompositeReferentialDataQuery,
            CompositeAudienceFiltersQuery,
        ],
        filters: List[FilteredQueryFilterItem],
        name: str,
        group_by: Union[List[ProductAnalyticsGroupBy], UnsetType] = unset,
        **kwargs,
    ):
        """
        Aggregate query results computed based on a filtered stream of data results.
        This query type represents filtering the base_query using the filter_query, and then aggregating the resulting rows

        :param base_query: Query the events platform for a list of events - also supports optional aggregations
        :type base_query: CompositeEventsPlatformQuery

        :param compute: Aggregations to compute over the data results from the filtered list.
            This is a required field for aggregate queries.
        :type compute: [CompositeCompute]

        :param data_source: Data source for the query.
        :type data_source: AggregateFilteredQueryDataSource

        :param filter_query: Queries which can be used within the composite queries API as sub-queries
            These can be used as the right side of a joined query
            For example, a filter_query or an augment_query
        :type filter_query: CompositeSourceSubQuery

        :param filters: Filters.
        :type filters: [FilteredQueryFilterItem]

        :param group_by: How to group the results of the aggregate query
            undefined or empty array means no grouping
        :type group_by: [ProductAnalyticsGroupBy], optional

        :param name: Name.
        :type name: str
        """
        if group_by is not unset:
            kwargs["group_by"] = group_by
        super().__init__(kwargs)

        self_.base_query = base_query
        self_.compute = compute
        self_.data_source = data_source
        self_.filter_query = filter_query
        self_.filters = filters
        self_.name = name
