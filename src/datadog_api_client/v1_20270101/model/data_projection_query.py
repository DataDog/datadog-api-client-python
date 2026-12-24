# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class DataProjectionQuery(ModelComposed):
    def __init__(self, **kwargs):
        """
        Data Projection Query.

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

        :param indexes: The indexes in which to search for events (logs-specific)
        :type indexes: [str], optional

        :param query_string: search string - events platform syntax
        :type query_string: str

        :param storage: Storage Type.
        :type storage: StorageType, optional

        :param dataset_id: Dataset id.
        :type dataset_id: str, none_type

        :param dataset_provider: Product page that published the dataset queried by a `DatasetListQuery`. `ddsql_query` is the only provider currently supported for host map widgets.
        :type dataset_provider: PublishedDatasetProvider

        :param filter: Filter applied to the dataset's rows, using events-style search syntax.
        :type filter: str, optional

        :param limit: Limit.
        :type limit: float, optional

        :param sort: Sort configuration for dataset list queries.
        :type sort: DatasetListQuerySort, optional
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
        from datadog_api_client.v1_20270101.model.aggregate_augmented_query import AggregateAugmentedQuery
        from datadog_api_client.v1_20270101.model.events_platform_data_projection_query_definition import (
            EventsPlatformDataProjectionQueryDefinition,
        )
        from datadog_api_client.v1_20270101.model.dataset_list_query import DatasetListQuery

        return {
            "oneOf": [
                AggregateAugmentedQuery,
                EventsPlatformDataProjectionQueryDefinition,
                DatasetListQuery,
            ],
        }
