# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class ListCompositeQuery(ModelComposed):
    def __init__(self, **kwargs):
        """
        The set of composite queries that can be used in the list query API
        These query types do not define aggregations over the data

        :param base_query: Query the events platform for a list of events - also supports optional aggregations
        :type base_query: CompositeEventsPlatformQuery

        :param context: Used to support view-in-context on the events stream
        :type context: EventsContext, optional

        :param data_source: Data source for the query.
        :type data_source: ListFilteredQueryDataSource

        :param filter_query: Queries which can be used within the composite queries API as sub-queries
            These can be used as the right side of a joined query
            For example, a filter_query or an augment_query
        :type filter_query: CompositeSourceSubQuery

        :param filters: Filters.
        :type filters: [FilteredQueryFilterItem]

        :param name: Name.
        :type name: str

        :param augment_query: Queries which can be used within the composite queries API as sub-queries
            These can be used as the right side of a joined query
            For example, a filter_query or an augment_query
        :type augment_query: CompositeSourceSubQuery

        :param join_condition: Join condition for an augmented dataset query.
        :type join_condition: AugmentedQueryJoinCondition

        :param segment_query: Reference to a Product Analytics segment by ID.
        :type segment_query: SegmentQueryRef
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
        from datadog_api_client.v1_20270101.model.list_filtered_query import ListFilteredQuery
        from datadog_api_client.v1_20270101.model.list_augmented_query import ListAugmentedQuery
        from datadog_api_client.v1_20270101.model.list_segment_query import ListSegmentQuery

        return {
            "oneOf": [
                ListFilteredQuery,
                ListAugmentedQuery,
                ListSegmentQuery,
            ],
        }
