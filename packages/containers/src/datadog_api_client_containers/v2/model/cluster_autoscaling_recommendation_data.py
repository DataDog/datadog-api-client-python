# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_attributes import (
        ClusterAutoscalingRecommendationAttributes,
    )
    from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_type import (
        ClusterAutoscalingRecommendationType,
    )


class ClusterAutoscalingRecommendationData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_attributes import (
            ClusterAutoscalingRecommendationAttributes,
        )
        from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_type import (
            ClusterAutoscalingRecommendationType,
        )

        return {
            "attributes": (ClusterAutoscalingRecommendationAttributes,),
            "id": (str,),
            "type": (ClusterAutoscalingRecommendationType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ClusterAutoscalingRecommendationAttributes,
        id: str,
        type: ClusterAutoscalingRecommendationType,
        **kwargs,
    ):
        """
        A cluster autoscaling recommendation for one node pool.

        :param attributes: The recommended and current capacity for one node pool.
        :type attributes: ClusterAutoscalingRecommendationAttributes

        :param id: A composite identifier derived from the cluster ID and node pool name.
        :type id: str

        :param type: The JSON:API resource type for a node pool recommendation.
        :type type: ClusterAutoscalingRecommendationType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
