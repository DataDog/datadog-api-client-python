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
    from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_alternate_instance_type import (
        ClusterAutoscalingRecommendationAlternateInstanceType,
    )


class ClusterAutoscalingRecommendationAllocation(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_alternate_instance_type import (
            ClusterAutoscalingRecommendationAlternateInstanceType,
        )

        return {
            "alternate_instance_types": ([ClusterAutoscalingRecommendationAlternateInstanceType],),
            "capacity_type": (str,),
            "cost_per_hour": (float,),
            "instance_type": (str,),
            "node_count": (int,),
            "performance_adjusted_cost_per_hour": (float,),
        }

    attribute_map = {
        "alternate_instance_types": "alternate_instance_types",
        "capacity_type": "capacity_type",
        "cost_per_hour": "cost_per_hour",
        "instance_type": "instance_type",
        "node_count": "node_count",
        "performance_adjusted_cost_per_hour": "performance_adjusted_cost_per_hour",
    }

    def __init__(
        self_,
        capacity_type: str,
        cost_per_hour: float,
        instance_type: str,
        node_count: int,
        alternate_instance_types: Union[List[ClusterAutoscalingRecommendationAlternateInstanceType], UnsetType] = unset,
        performance_adjusted_cost_per_hour: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        An instance type allocation in a recommendation.

        :param alternate_instance_types: Scheduling-equivalent alternative instance types.
        :type alternate_instance_types: [ClusterAutoscalingRecommendationAlternateInstanceType], optional

        :param capacity_type: The instance purchasing model.
        :type capacity_type: str

        :param cost_per_hour: The estimated hourly cost of this allocation in US dollars.
        :type cost_per_hour: float

        :param instance_type: The cloud instance type.
        :type instance_type: str

        :param node_count: The number of nodes of this instance type.
        :type node_count: int

        :param performance_adjusted_cost_per_hour: The performance-adjusted hourly cost in US dollars, when available.
        :type performance_adjusted_cost_per_hour: float, optional
        """
        if alternate_instance_types is not unset:
            kwargs["alternate_instance_types"] = alternate_instance_types
        if performance_adjusted_cost_per_hour is not unset:
            kwargs["performance_adjusted_cost_per_hour"] = performance_adjusted_cost_per_hour
        super().__init__(kwargs)

        self_.capacity_type = capacity_type
        self_.cost_per_hour = cost_per_hour
        self_.instance_type = instance_type
        self_.node_count = node_count
