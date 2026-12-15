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
    from datadog_api_client.v2.model.metric_tag_aggregation_estimate_attributes import (
        MetricTagAggregationEstimateAttributes,
    )
    from datadog_api_client.v2.model.metric_tag_aggregation_estimate_type import MetricTagAggregationEstimateType


class MetricTagAggregationEstimate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_tag_aggregation_estimate_attributes import (
            MetricTagAggregationEstimateAttributes,
        )
        from datadog_api_client.v2.model.metric_tag_aggregation_estimate_type import MetricTagAggregationEstimateType

        return {
            "attributes": (MetricTagAggregationEstimateAttributes,),
            "id": (str,),
            "type": (MetricTagAggregationEstimateType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: MetricTagAggregationEstimateAttributes,
        id: str,
        type: MetricTagAggregationEstimateType,
        **kwargs,
    ):
        """
        Tag aggregation estimate for one metric.

        :param attributes: Attributes of a tag aggregation estimate. Cardinalities are Ingested timeseries, without the distribution multiplier.
        :type attributes: MetricTagAggregationEstimateAttributes

        :param id: Metric name.
        :type id: str

        :param type: Tag aggregation estimate resource type.
        :type type: MetricTagAggregationEstimateType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
