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
    from datadog_api_client.v1_20270101.model.aggregate_segment_query_data_source import AggregateSegmentQueryDataSource
    from datadog_api_client.v1_20270101.model.product_analytics_group_by import ProductAnalyticsGroupBy
    from datadog_api_client.v1_20270101.model.segment_query_ref import SegmentQueryRef


class AggregateSegmentQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.composite_events_platform_query import CompositeEventsPlatformQuery
        from datadog_api_client.v1_20270101.model.composite_compute import CompositeCompute
        from datadog_api_client.v1_20270101.model.aggregate_segment_query_data_source import (
            AggregateSegmentQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.product_analytics_group_by import ProductAnalyticsGroupBy
        from datadog_api_client.v1_20270101.model.segment_query_ref import SegmentQueryRef

        return {
            "base_query": (CompositeEventsPlatformQuery,),
            "compute": ([CompositeCompute],),
            "data_source": (AggregateSegmentQueryDataSource,),
            "group_by": ([ProductAnalyticsGroupBy],),
            "name": (str,),
            "segment_query": (SegmentQueryRef,),
        }

    attribute_map = {
        "base_query": "base_query",
        "compute": "compute",
        "data_source": "data_source",
        "group_by": "group_by",
        "name": "name",
        "segment_query": "segment_query",
    }

    def __init__(
        self_,
        base_query: CompositeEventsPlatformQuery,
        compute: List[CompositeCompute],
        data_source: AggregateSegmentQueryDataSource,
        name: str,
        segment_query: SegmentQueryRef,
        group_by: Union[List[ProductAnalyticsGroupBy], UnsetType] = unset,
        **kwargs,
    ):
        """
        Aggregate segment queries will be converted to either an AggregateFilteredQuery or an AggregateAugmentedQuery based on the segment query definition fetched using the segment id
        This conversion happens right before fetching the query results

        :param base_query: Query the events platform for a list of events - also supports optional aggregations
        :type base_query: CompositeEventsPlatformQuery

        :param compute: Aggregations to compute over the data results from the segment.
            This is a required field for aggregate queries.
        :type compute: [CompositeCompute]

        :param data_source: Data source for the query.
        :type data_source: AggregateSegmentQueryDataSource

        :param group_by: How to group the results of the aggregate query
            undefined or empty array means no grouping
        :type group_by: [ProductAnalyticsGroupBy], optional

        :param name: Name.
        :type name: str

        :param segment_query: Reference to a Product Analytics segment by ID.
        :type segment_query: SegmentQueryRef
        """
        if group_by is not unset:
            kwargs["group_by"] = group_by
        super().__init__(kwargs)

        self_.base_query = base_query
        self_.compute = compute
        self_.data_source = data_source
        self_.name = name
        self_.segment_query = segment_query
