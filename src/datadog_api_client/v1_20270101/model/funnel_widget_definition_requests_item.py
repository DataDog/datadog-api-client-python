# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class FunnelWidgetDefinitionRequestsItem(ModelComposed):
    def __init__(self, **kwargs):
        """
        Funnel Widget Definition Requests Item.

        :param query: The legacy funnel is still used by RUM Funnel users, but no further feature updates will be made to it.
        :type query: LegacyFunnelQuery

        :param request_type: Request type discriminator.
        :type request_type: LegacyFunnelRequestRequestType

        :param comparison_segments: Segment IDs for comparison bars (one ID = one bar)
        :type comparison_segments: [str], optional

        :param comparison_time: Specifies the duration of the comparison period used to retrieve past data.
            This defines how far back in time the comparison should look.

            If the `type` is set to `'custom_timeframe'`, then the `custom_timeframe` field
            must also be provided to define the specific comparison range.
        :type comparison_time: ChangeDuration, optional
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v1_20270101.model.legacy_funnel_request import LegacyFunnelRequest
        from datadog_api_client.v1_20270101.model.user_journey_funnel_request import UserJourneyFunnelRequest

        return {
            "oneOf": [
                LegacyFunnelRequest,
                UserJourneyFunnelRequest,
            ],
        }
