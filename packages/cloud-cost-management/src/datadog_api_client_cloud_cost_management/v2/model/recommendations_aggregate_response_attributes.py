# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_bucket import (
        RecommendationsAggregateBucket,
    )


class RecommendationsAggregateResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_bucket import (
            RecommendationsAggregateBucket,
        )

        return {
            "buckets": ([RecommendationsAggregateBucket],),
        }

    attribute_map = {
        "buckets": "buckets",
    }

    def __init__(self_, buckets: List[RecommendationsAggregateBucket], **kwargs):
        """
        The aggregation results.

        :param buckets: The buckets, ordered by the first ``group_by`` field, then by each following field within it. Empty
            when no recommendation matched.
        :type buckets: [RecommendationsAggregateBucket]
        """
        super().__init__(kwargs)

        self_.buckets = buckets
