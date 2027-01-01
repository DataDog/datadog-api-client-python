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
    from datadog_api_client.v1_20270101.model.change_duration import ChangeDuration
    from datadog_api_client.v1_20270101.model.user_journey_funnel_query import UserJourneyFunnelQuery
    from datadog_api_client.v1_20270101.model.user_journey_funnel_request_request_type import (
        UserJourneyFunnelRequestRequestType,
    )
    from datadog_api_client.v1_20270101.model.change_duration_custom_timeframe import ChangeDurationCustomTimeframe
    from datadog_api_client.v1_20270101.model.change_duration_type import ChangeDurationType


class UserJourneyFunnelRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.change_duration import ChangeDuration
        from datadog_api_client.v1_20270101.model.user_journey_funnel_query import UserJourneyFunnelQuery
        from datadog_api_client.v1_20270101.model.user_journey_funnel_request_request_type import (
            UserJourneyFunnelRequestRequestType,
        )

        return {
            "comparison_segments": ([str],),
            "comparison_time": (ChangeDuration,),
            "query": (UserJourneyFunnelQuery,),
            "request_type": (UserJourneyFunnelRequestRequestType,),
        }

    attribute_map = {
        "comparison_segments": "comparison_segments",
        "comparison_time": "comparison_time",
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(
        self_,
        query: UserJourneyFunnelQuery,
        request_type: UserJourneyFunnelRequestRequestType,
        comparison_segments: Union[List[str], UnsetType] = unset,
        comparison_time: Union[ChangeDuration, ChangeDurationCustomTimeframe, ChangeDurationType, UnsetType] = unset,
        **kwargs,
    ):
        """
        User Journey Funnel Request.

        :param comparison_segments: Segment IDs for comparison bars (one ID = one bar)
        :type comparison_segments: [str], optional

        :param comparison_time: Specifies the duration of the comparison period used to retrieve past data.
            This defines how far back in time the comparison should look.

            If the ``type`` is set to ``'custom_timeframe'`` , then the ``custom_timeframe`` field
            must also be provided to define the specific comparison range.
        :type comparison_time: ChangeDuration, optional

        :param query: User Journey Funnel Query.
        :type query: UserJourneyFunnelQuery

        :param request_type: Request type discriminator.
        :type request_type: UserJourneyFunnelRequestRequestType
        """
        if comparison_segments is not unset:
            kwargs["comparison_segments"] = comparison_segments
        if comparison_time is not unset:
            kwargs["comparison_time"] = comparison_time
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
