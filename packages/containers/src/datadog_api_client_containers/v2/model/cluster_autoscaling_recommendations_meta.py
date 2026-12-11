# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_totals import (
        ClusterAutoscalingRecommendationTotals,
    )


class ClusterAutoscalingRecommendationsMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_totals import (
            ClusterAutoscalingRecommendationTotals,
        )

        return {
            "generated_at": (datetime,),
            "recommendation_version": (UUID,),
            "stale": (bool,),
            "totals": (ClusterAutoscalingRecommendationTotals,),
        }

    attribute_map = {
        "generated_at": "generated_at",
        "recommendation_version": "recommendation_version",
        "stale": "stale",
        "totals": "totals",
    }

    def __init__(
        self_,
        generated_at: datetime,
        recommendation_version: UUID,
        stale: bool,
        totals: ClusterAutoscalingRecommendationTotals,
        **kwargs,
    ):
        """
        Metadata shared by all recommendations in the response.

        :param generated_at: The time at which the recommendations were generated.
        :type generated_at: datetime

        :param recommendation_version: An opaque UUID identifying the recommendation run.
        :type recommendation_version: UUID

        :param stale: If ``true`` , the latest run failed and the response contains the most recent successful recommendations.
        :type stale: bool

        :param totals: Hourly cost totals across all returned node pools.
        :type totals: ClusterAutoscalingRecommendationTotals
        """
        super().__init__(kwargs)

        self_.generated_at = generated_at
        self_.recommendation_version = recommendation_version
        self_.stale = stale
        self_.totals = totals
