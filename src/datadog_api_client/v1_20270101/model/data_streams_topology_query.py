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
    from datadog_api_client.v1_20270101.model.data_streams_topology_query_data_source import (
        DataStreamsTopologyQueryDataSource,
    )


class DataStreamsTopologyQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.data_streams_topology_query_data_source import (
            DataStreamsTopologyQueryDataSource,
        )

        return {
            "data_source": (DataStreamsTopologyQueryDataSource,),
            "filters": ([str],),
            "query_string": (str,),
            "service": (str,),
        }

    attribute_map = {
        "data_source": "data_source",
        "filters": "filters",
        "query_string": "query_string",
        "service": "service",
    }

    def __init__(
        self_,
        data_source: DataStreamsTopologyQueryDataSource,
        filters: List[str],
        query_string: Union[str, UnsetType] = unset,
        service: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data Streams Topology Query.

        :param data_source: Data source for the query.
        :type data_source: DataStreamsTopologyQueryDataSource

        :param filters: Env and hostGroup selections (supports multiple selections).
        :type filters: [str]

        :param query_string: Query string used to filter results. An empty string matches all entries.
        :type query_string: str, optional

        :param service: APM service name.
        :type service: str, optional
        """
        if query_string is not unset:
            kwargs["query_string"] = query_string
        if service is not unset:
            kwargs["service"] = service
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.filters = filters
