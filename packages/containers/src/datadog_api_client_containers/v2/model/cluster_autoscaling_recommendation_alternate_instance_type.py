# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class ClusterAutoscalingRecommendationAlternateInstanceType(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "cost_per_hour": (float,),
            "instance_type": (str,),
            "performance_adjusted_cost_per_hour": (float,),
        }

    attribute_map = {
        "cost_per_hour": "cost_per_hour",
        "instance_type": "instance_type",
        "performance_adjusted_cost_per_hour": "performance_adjusted_cost_per_hour",
    }

    def __init__(
        self_,
        cost_per_hour: float,
        instance_type: str,
        performance_adjusted_cost_per_hour: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        A scheduling-equivalent alternative instance type.

        :param cost_per_hour: The estimated hourly cost in US dollars.
        :type cost_per_hour: float

        :param instance_type: The alternative cloud instance type.
        :type instance_type: str

        :param performance_adjusted_cost_per_hour: The performance-adjusted hourly cost in US dollars, when available.
        :type performance_adjusted_cost_per_hour: float, optional
        """
        if performance_adjusted_cost_per_hour is not unset:
            kwargs["performance_adjusted_cost_per_hour"] = performance_adjusted_cost_per_hour
        super().__init__(kwargs)

        self_.cost_per_hour = cost_per_hour
        self_.instance_type = instance_type
