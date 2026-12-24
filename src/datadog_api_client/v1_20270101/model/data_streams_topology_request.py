# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.data_streams_topology_query import DataStreamsTopologyQuery
    from datadog_api_client.v1_20270101.model.data_streams_topology_request_request_type import (
        DataStreamsTopologyRequestRequestType,
    )


class DataStreamsTopologyRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.data_streams_topology_query import DataStreamsTopologyQuery
        from datadog_api_client.v1_20270101.model.data_streams_topology_request_request_type import (
            DataStreamsTopologyRequestRequestType,
        )

        return {
            "query": (DataStreamsTopologyQuery,),
            "request_type": (DataStreamsTopologyRequestRequestType,),
        }

    attribute_map = {
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(self_, query: DataStreamsTopologyQuery, request_type: DataStreamsTopologyRequestRequestType, **kwargs):
        """
        Data Streams Topology Request.

        :param query: Data Streams Topology Query.
        :type query: DataStreamsTopologyQuery

        :param request_type: Request type discriminator.
        :type request_type: DataStreamsTopologyRequestRequestType
        """
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
