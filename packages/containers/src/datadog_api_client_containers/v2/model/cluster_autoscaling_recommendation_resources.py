# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class ClusterAutoscalingRecommendationResources(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "cost_per_hour": (float,),
            "cpu_millicores": (int,),
            "cpu_usage_percent": (float,),
            "idle_cost_per_hour": (float,),
            "memory_bytes": (int,),
            "memory_usage_percent": (float,),
        }

    attribute_map = {
        "cost_per_hour": "cost_per_hour",
        "cpu_millicores": "cpu_millicores",
        "cpu_usage_percent": "cpu_usage_percent",
        "idle_cost_per_hour": "idle_cost_per_hour",
        "memory_bytes": "memory_bytes",
        "memory_usage_percent": "memory_usage_percent",
    }

    def __init__(
        self_,
        cost_per_hour: float,
        cpu_millicores: int,
        cpu_usage_percent: float,
        idle_cost_per_hour: float,
        memory_bytes: int,
        memory_usage_percent: float,
        **kwargs,
    ):
        """
        Cost, utilization, and capacity values for a node pool configuration.

        :param cost_per_hour: Estimated hourly cost in US dollars.
        :type cost_per_hour: float

        :param cpu_millicores: Total CPU capacity in millicores.
        :type cpu_millicores: int

        :param cpu_usage_percent: CPU utilization as a fraction between 0 and 1.
        :type cpu_usage_percent: float

        :param idle_cost_per_hour: Estimated hourly cost of idle capacity in US dollars.
        :type idle_cost_per_hour: float

        :param memory_bytes: Total memory capacity in bytes.
        :type memory_bytes: int

        :param memory_usage_percent: Memory utilization as a fraction between 0 and 1.
        :type memory_usage_percent: float
        """
        super().__init__(kwargs)

        self_.cost_per_hour = cost_per_hour
        self_.cpu_millicores = cpu_millicores
        self_.cpu_usage_percent = cpu_usage_percent
        self_.idle_cost_per_hour = idle_cost_per_hour
        self_.memory_bytes = memory_bytes
        self_.memory_usage_percent = memory_usage_percent
