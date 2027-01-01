# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.list_stream_column import ListStreamColumn
    from datadog_api_client.v1_20270101.model.dataset_list_request_query import DatasetListRequestQuery
    from datadog_api_client.v1_20270101.model.dataset_list_request_request_type import DatasetListRequestRequestType
    from datadog_api_client.v1_20270101.model.dataset_list_query import DatasetListQuery
    from datadog_api_client.v1_20270101.model.relational_data_query import RelationalDataQuery


class DatasetListRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.list_stream_column import ListStreamColumn
        from datadog_api_client.v1_20270101.model.dataset_list_request_query import DatasetListRequestQuery
        from datadog_api_client.v1_20270101.model.dataset_list_request_request_type import DatasetListRequestRequestType

        return {
            "columns": ([ListStreamColumn],),
            "query": (DatasetListRequestQuery,),
            "request_type": (DatasetListRequestRequestType,),
        }

    attribute_map = {
        "columns": "columns",
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(
        self_,
        columns: List[ListStreamColumn],
        query: Union[DatasetListRequestQuery, DatasetListQuery, RelationalDataQuery],
        request_type: DatasetListRequestRequestType,
        **kwargs,
    ):
        """
        Dataset List Request.

        :param columns: Columns to display.
        :type columns: [ListStreamColumn]

        :param query: Dataset List Request Query.
        :type query: DatasetListRequestQuery

        :param request_type: Request type discriminator.
        :type request_type: DatasetListRequestRequestType
        """
        super().__init__(kwargs)

        self_.columns = columns
        self_.query = query
        self_.request_type = request_type
