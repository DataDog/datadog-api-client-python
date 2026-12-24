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
    from datadog_api_client.v1_20270101.model.dora_list_stream_query_data_source import DoraListStreamQueryDataSource
    from datadog_api_client.v1_20270101.model.dora_indexes import DoraIndexes
    from datadog_api_client.v1_20270101.model.list_stream_sort import ListStreamSort


class DoraListStreamQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.dora_list_stream_query_data_source import (
            DoraListStreamQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.dora_indexes import DoraIndexes
        from datadog_api_client.v1_20270101.model.list_stream_sort import ListStreamSort

        return {
            "cross_org_uuids": ([str],),
            "data_source": (DoraListStreamQueryDataSource,),
            "indexes": ([DoraIndexes],),
            "query_string": (str,),
            "sort": (ListStreamSort,),
        }

    attribute_map = {
        "cross_org_uuids": "cross_org_uuids",
        "data_source": "data_source",
        "indexes": "indexes",
        "query_string": "query_string",
        "sort": "sort",
    }

    def __init__(
        self_,
        data_source: DoraListStreamQueryDataSource,
        indexes: List[DoraIndexes],
        query_string: str,
        cross_org_uuids: Union[List[str], UnsetType] = unset,
        sort: Union[ListStreamSort, UnsetType] = unset,
        **kwargs,
    ):
        """
        Query for a list stream of DORA data (deployments or pull requests), used by
        the DORA list-stream dashboard widget.

        :param cross_org_uuids: Source organization UUIDs for cross-organization queries.
        :type cross_org_uuids: [str], optional

        :param data_source: Data source for the query.
        :type data_source: DoraListStreamQueryDataSource

        :param indexes: Which DORA dataset the widget lists. The list-stream widget uses a single
            index: ``deployment`` for a deployments list or ``pull_request`` for a pull
            requests list.
        :type indexes: [DoraIndexes]

        :param query_string: Search query filtering the DORA results, written in the DORA explorer
            search syntax (the same syntax as the DORA search bar).
        :type query_string: str

        :param sort: List Stream Sort.
        :type sort: ListStreamSort, optional
        """
        if cross_org_uuids is not unset:
            kwargs["cross_org_uuids"] = cross_org_uuids
        if sort is not unset:
            kwargs["sort"] = sort
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.indexes = indexes
        self_.query_string = query_string
