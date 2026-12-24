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
    from datadog_api_client.v1_20270101.model.list_stream_column import ListStreamColumn
    from datadog_api_client.v1_20270101.model.infrastructure_list_query import InfrastructureListQuery
    from datadog_api_client.v1_20270101.model.infrastructure_list_request_request_type import (
        InfrastructureListRequestRequestType,
    )
    from datadog_api_client.v1_20270101.model.list_stream_sort import ListStreamSort


class InfrastructureListRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.list_stream_column import ListStreamColumn
        from datadog_api_client.v1_20270101.model.infrastructure_list_query import InfrastructureListQuery
        from datadog_api_client.v1_20270101.model.infrastructure_list_request_request_type import (
            InfrastructureListRequestRequestType,
        )
        from datadog_api_client.v1_20270101.model.list_stream_sort import ListStreamSort

        return {
            "columns": ([ListStreamColumn],),
            "query": (InfrastructureListQuery,),
            "request_type": (InfrastructureListRequestRequestType,),
            "sort": (ListStreamSort,),
        }

    attribute_map = {
        "columns": "columns",
        "query": "query",
        "request_type": "request_type",
        "sort": "sort",
    }

    def __init__(
        self_,
        columns: List[ListStreamColumn],
        query: InfrastructureListQuery,
        request_type: InfrastructureListRequestRequestType,
        sort: Union[ListStreamSort, UnsetType] = unset,
        **kwargs,
    ):
        """
        Request type for querying infrastructure resources (K8s, ECS, containers, processes)

        :param columns: Columns to surface in the table. When empty, the table uses its built-in
            default columns. When populated, the widget controls the visible columns
            and persists table-menu changes back into this list.
        :type columns: [ListStreamColumn]

        :param query: Infrastructure List Query.
        :type query: InfrastructureListQuery

        :param request_type: Request type discriminator.
        :type request_type: InfrastructureListRequestRequestType

        :param sort: List Stream Sort.
        :type sort: ListStreamSort, optional
        """
        if sort is not unset:
            kwargs["sort"] = sort
        super().__init__(kwargs)

        self_.columns = columns
        self_.query = query
        self_.request_type = request_type
