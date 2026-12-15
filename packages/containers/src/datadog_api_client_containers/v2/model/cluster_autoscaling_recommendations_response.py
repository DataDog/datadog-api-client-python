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
    from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_data import (
        ClusterAutoscalingRecommendationData,
    )
    from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendations_meta import (
        ClusterAutoscalingRecommendationsMeta,
    )


class ClusterAutoscalingRecommendationsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_data import (
            ClusterAutoscalingRecommendationData,
        )
        from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendations_meta import (
            ClusterAutoscalingRecommendationsMeta,
        )

        return {
            "data": ([ClusterAutoscalingRecommendationData],),
            "meta": (ClusterAutoscalingRecommendationsMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[ClusterAutoscalingRecommendationData],
        meta: Union[ClusterAutoscalingRecommendationsMeta, UnsetType] = unset,
        **kwargs,
    ):
        """
        The latest periodic cluster autoscaling recommendations.

        :param data: One recommendation for each included node pool.
        :type data: [ClusterAutoscalingRecommendationData]

        :param meta: Metadata shared by all recommendations in the response.
        :type meta: ClusterAutoscalingRecommendationsMeta, optional
        """
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.data = data
