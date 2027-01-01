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
    from datadog_api_client.v1_20270101.model.between_mode_query import BetweenModeQuery
    from datadog_api_client.v1_20270101.model.journey_map_viz_request_request_type import (
        JourneyMapVizRequestRequestType,
    )


class JourneyMapVizRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.between_mode_query import BetweenModeQuery
        from datadog_api_client.v1_20270101.model.journey_map_viz_request_request_type import (
            JourneyMapVizRequestRequestType,
        )

        return {
            "query": (BetweenModeQuery,),
            "request_type": (JourneyMapVizRequestRequestType,),
        }

    attribute_map = {
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(self_, query: BetweenModeQuery, request_type: JourneyMapVizRequestRequestType, **kwargs):
        """
        Journey Map Viz Request.

        :param query: Journey Map query visualizing paths between two funnel steps.
        :type query: BetweenModeQuery

        :param request_type: Request type discriminator.
        :type request_type: JourneyMapVizRequestRequestType
        """
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
