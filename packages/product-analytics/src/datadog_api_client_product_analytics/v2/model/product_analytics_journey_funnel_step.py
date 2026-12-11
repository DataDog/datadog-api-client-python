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
    from datadog_api_client_product_analytics.v2.model.product_analytics_journey_funnel_step_group import (
        ProductAnalyticsJourneyFunnelStepGroup,
    )


class ProductAnalyticsJourneyFunnelStep(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.product_analytics_elapsed_time import (
            ProductAnalyticsElapsedTime,
        )
        from datadog_api_client_product_analytics.v2.model.product_analytics_journey_funnel_step_group import (
            ProductAnalyticsJourneyFunnelStepGroup,
        )

        return {
            "elapsed_time_to_next_step": (ProductAnalyticsElapsedTime,),
            "groups": ([ProductAnalyticsJourneyFunnelStepGroup],),
            "label": (str,),
            "unit": (str,),
            "value": (float,),
        }

    attribute_map = {
        "elapsed_time_to_next_step": "elapsed_time_to_next_step",
        "groups": "groups",
        "label": "label",
        "unit": "unit",
        "value": "value",
    }

    def __init__(
        self_,
        label: str,
        unit: str,
        value: float,
        elapsed_time_to_next_step: Union[ProductAnalyticsElapsedTime, UnsetType] = unset,
        groups: Union[List[ProductAnalyticsJourneyFunnelStepGroup], UnsetType] = unset,
        **kwargs,
    ):
        """
        A single step of the funnel with its conversion counts and timings. The last step has no
        ``elapsed_time_to_next_step`` , in the step and in its groups.

        :param elapsed_time_to_next_step: Elapsed time statistics (min/max/avg in milliseconds).
        :type elapsed_time_to_next_step: ProductAnalyticsElapsedTime, optional

        :param groups: Breakdown of this step by the requested group-by facets. The response omits this field when the query has
            no group-by.
        :type groups: [ProductAnalyticsJourneyFunnelStepGroup], optional

        :param label: Label of the step, derived from the node alias.
        :type label: str

        :param unit: The unit of ``value`` , such as ``session`` , ``user`` or ``%`` , depending on the compute metric.
        :type unit: str

        :param value: Value of the computed metric at this step.
        :type value: float
        """
        if elapsed_time_to_next_step is not unset:
            kwargs["elapsed_time_to_next_step"] = elapsed_time_to_next_step
        if groups is not unset:
            kwargs["groups"] = groups
        super().__init__(kwargs)

        self_.label = label
        self_.unit = unit
        self_.value = value
