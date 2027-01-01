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
    from datadog_api_client.v1_20270101.model.user_journey_funnel_query_compute_aggregation import (
        UserJourneyFunnelQueryComputeAggregation,
    )
    from datadog_api_client.v1_20270101.model.user_journey_funnel_query_compute_metric import (
        UserJourneyFunnelQueryComputeMetric,
    )


class UserJourneyFunnelQueryCompute(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.user_journey_funnel_query_compute_aggregation import (
            UserJourneyFunnelQueryComputeAggregation,
        )
        from datadog_api_client.v1_20270101.model.user_journey_funnel_query_compute_metric import (
            UserJourneyFunnelQueryComputeMetric,
        )

        return {
            "aggregation": (UserJourneyFunnelQueryComputeAggregation,),
            "metric": (UserJourneyFunnelQueryComputeMetric,),
        }

    attribute_map = {
        "aggregation": "aggregation",
        "metric": "metric",
    }

    def __init__(
        self_,
        aggregation: UserJourneyFunnelQueryComputeAggregation,
        metric: UserJourneyFunnelQueryComputeMetric,
        **kwargs,
    ):
        """
        Aggregation computation configuration.

        :param aggregation: User Journey Funnel Query Compute Aggregation.
        :type aggregation: UserJourneyFunnelQueryComputeAggregation

        :param metric: User Journey Funnel Query Compute Metric.
        :type metric: UserJourneyFunnelQueryComputeMetric
        """
        super().__init__(kwargs)

        self_.aggregation = aggregation
        self_.metric = metric
