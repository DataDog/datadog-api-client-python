# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.metric_tag_aggregation_estimate import MetricTagAggregationEstimate


class MetricTagAggregationEstimateListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_tag_aggregation_estimate import MetricTagAggregationEstimate

        return {
            "data": ([MetricTagAggregationEstimate],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[MetricTagAggregationEstimate], **kwargs):
        """
        One tag aggregation estimate per requested metric, in request order.

        :param data: Tag aggregation estimates.
        :type data: [MetricTagAggregationEstimate]
        """
        super().__init__(kwargs)

        self_.data = data
