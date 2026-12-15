# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_product_analytics.v2.model.product_analytics_elapsed_time import ProductAnalyticsElapsedTime
    from datadog_api_client_product_analytics.v2.model.product_analytics_journey_funnel_step import (
        ProductAnalyticsJourneyFunnelStep,
    )


class ProductAnalyticsJourneyFunnelResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.product_analytics_elapsed_time import (
            ProductAnalyticsElapsedTime,
        )
        from datadog_api_client_product_analytics.v2.model.product_analytics_journey_funnel_step import (
            ProductAnalyticsJourneyFunnelStep,
        )

        return {
            "end_to_end_conversion_rate": (float,),
            "end_to_end_elapsed_time": (ProductAnalyticsElapsedTime,),
            "funnel_steps": ([ProductAnalyticsJourneyFunnelStep],),
            "initial_count": (int,),
        }

    attribute_map = {
        "end_to_end_conversion_rate": "end_to_end_conversion_rate",
        "end_to_end_elapsed_time": "end_to_end_elapsed_time",
        "funnel_steps": "funnel_steps",
        "initial_count": "initial_count",
    }

    def __init__(
        self_,
        end_to_end_conversion_rate: float,
        funnel_steps: List[ProductAnalyticsJourneyFunnelStep],
        end_to_end_elapsed_time: Union[ProductAnalyticsElapsedTime, UnsetType] = unset,
        initial_count: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a journey funnel response. ``end_to_end_elapsed_time`` is omitted when no entity converts, for
        example for a one-step funnel or when conversion is 0.

        :param end_to_end_conversion_rate: Conversion rate from the first step to the last step.
        :type end_to_end_conversion_rate: float

        :param end_to_end_elapsed_time: Elapsed time statistics (min/max/avg in milliseconds).
        :type end_to_end_elapsed_time: ProductAnalyticsElapsedTime, optional

        :param funnel_steps: The funnel steps, in the order given by the search expression.
        :type funnel_steps: [ProductAnalyticsJourneyFunnelStep]

        :param initial_count: Number of entities that entered the funnel. The service does not return this field. Use the ``value`` of
            the first entry in ``funnel_steps`` only when the query counts the joined entity. For rates or other
            aggregates, run a separate entity-count query to get the number of entrants.
        :type initial_count: int, optional
        """
        if end_to_end_elapsed_time is not unset:
            kwargs["end_to_end_elapsed_time"] = end_to_end_elapsed_time
        if initial_count is not unset:
            kwargs["initial_count"] = initial_count
        super().__init__(kwargs)

        self_.end_to_end_conversion_rate = end_to_end_conversion_rate
        self_.funnel_steps = funnel_steps
