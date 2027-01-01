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
    from datadog_api_client.v1_20270101.model.network_sankey_query import NetworkSankeyQuery
    from datadog_api_client.v1_20270101.model.network_sankey_request_request_type import NetworkSankeyRequestRequestType


class NetworkSankeyRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.network_sankey_query import NetworkSankeyQuery
        from datadog_api_client.v1_20270101.model.network_sankey_request_request_type import (
            NetworkSankeyRequestRequestType,
        )

        return {
            "query": (NetworkSankeyQuery,),
            "request_type": (NetworkSankeyRequestRequestType,),
        }

    attribute_map = {
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(self_, query: NetworkSankeyQuery, request_type: NetworkSankeyRequestRequestType, **kwargs):
        """
        Network Sankey Request.

        :param query: Network Sankey Query.
        :type query: NetworkSankeyQuery

        :param request_type: Request type discriminator.
        :type request_type: NetworkSankeyRequestRequestType
        """
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
