# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.rum_sankey_query import RumSankeyQuery
    from datadog_api_client.v1_20270101.model.rum_sankey_request_request_type import RumSankeyRequestRequestType
    from datadog_api_client.v1_20270101.model.rum_source_sankey_query import RumSourceSankeyQuery
    from datadog_api_client.v1_20270101.model.rum_target_sankey_query import RumTargetSankeyQuery


class RumSankeyRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.rum_sankey_query import RumSankeyQuery
        from datadog_api_client.v1_20270101.model.rum_sankey_request_request_type import RumSankeyRequestRequestType

        return {
            "query": (RumSankeyQuery,),
            "request_type": (RumSankeyRequestRequestType,),
        }

    attribute_map = {
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(
        self_,
        query: Union[RumSankeyQuery, RumSourceSankeyQuery, RumTargetSankeyQuery],
        request_type: RumSankeyRequestRequestType,
        **kwargs,
    ):
        """
        Rum Sankey Request.

        :param query: Rum Sankey Query.
        :type query: RumSankeyQuery

        :param request_type: Request type discriminator.
        :type request_type: RumSankeyRequestRequestType
        """
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
