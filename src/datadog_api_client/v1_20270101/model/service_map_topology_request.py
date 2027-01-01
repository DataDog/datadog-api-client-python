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
    from datadog_api_client.v1_20270101.model.service_map_query import ServiceMapQuery
    from datadog_api_client.v1_20270101.model.service_map_topology_request_request_type import (
        ServiceMapTopologyRequestRequestType,
    )


class ServiceMapTopologyRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.service_map_query import ServiceMapQuery
        from datadog_api_client.v1_20270101.model.service_map_topology_request_request_type import (
            ServiceMapTopologyRequestRequestType,
        )

        return {
            "query": (ServiceMapQuery,),
            "request_type": (ServiceMapTopologyRequestRequestType,),
        }

    attribute_map = {
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(self_, query: ServiceMapQuery, request_type: ServiceMapTopologyRequestRequestType, **kwargs):
        """
        Service Map Topology Request.

        :param query: Service Map Query.
        :type query: ServiceMapQuery

        :param request_type: Request type discriminator.
        :type request_type: ServiceMapTopologyRequestRequestType
        """
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
