# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class ClusterAutoscalingRecommendationTotals(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "current_cost_per_hour": (float,),
            "recommended_cost_per_hour": (float,),
            "savings_per_hour": (float,),
        }

    attribute_map = {
        "current_cost_per_hour": "current_cost_per_hour",
        "recommended_cost_per_hour": "recommended_cost_per_hour",
        "savings_per_hour": "savings_per_hour",
    }

    def __init__(
        self_, current_cost_per_hour: float, recommended_cost_per_hour: float, savings_per_hour: float, **kwargs
    ):
        """
        Hourly cost totals across all returned node pools.

        :param current_cost_per_hour: Estimated hourly cost of the current configuration in US dollars.
        :type current_cost_per_hour: float

        :param recommended_cost_per_hour: Estimated hourly cost of the recommended configuration in US dollars.
        :type recommended_cost_per_hour: float

        :param savings_per_hour: Estimated hourly savings in US dollars.
        :type savings_per_hour: float
        """
        super().__init__(kwargs)

        self_.current_cost_per_hour = current_cost_per_hour
        self_.recommended_cost_per_hour = recommended_cost_per_hour
        self_.savings_per_hour = savings_per_hour
