# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class DatasetListRequestQuery(ModelComposed):
    def __init__(self, **kwargs):
        """
        Dataset List Request Query.

        :param data_source: Data source for the query.
        :type data_source: DatasetListQueryDataSource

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

        :param table_name: Name of the table to query
            This uses the public API schema names, check the DDSQL Editor schema side panel for the list of tables
        :type table_name: str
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
        from datadog_api_client.v1_20270101.model.dataset_list_query import DatasetListQuery
        from datadog_api_client.v1_20270101.model.relational_data_query import RelationalDataQuery

        return {
            "oneOf": [
                DatasetListQuery,
                RelationalDataQuery,
            ],
        }
