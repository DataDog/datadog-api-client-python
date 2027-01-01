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
    from datadog_api_client.v1_20270101.model.topology_map_network_path_query import TopologyMapNetworkPathQuery
    from datadog_api_client.v1_20270101.model.network_path_topology_request_request_type import (
        NetworkPathTopologyRequestRequestType,
    )


class NetworkPathTopologyRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.topology_map_network_path_query import TopologyMapNetworkPathQuery
        from datadog_api_client.v1_20270101.model.network_path_topology_request_request_type import (
            NetworkPathTopologyRequestRequestType,
        )

        return {
            "query": (TopologyMapNetworkPathQuery,),
            "request_type": (NetworkPathTopologyRequestRequestType,),
        }

    attribute_map = {
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(
        self_, query: TopologyMapNetworkPathQuery, request_type: NetworkPathTopologyRequestRequestType, **kwargs
    ):
        """
        Network Path Topology Request.

        :param query: Topology Map Network Path Query.
        :type query: TopologyMapNetworkPathQuery

        :param request_type: Request type discriminator.
        :type request_type: NetworkPathTopologyRequestRequestType
        """
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
