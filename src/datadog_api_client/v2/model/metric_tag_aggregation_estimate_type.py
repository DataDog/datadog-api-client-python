# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MetricTagAggregationEstimateType(ModelSimple):
    """
    Tag aggregation estimate resource type.

    :param value: If omitted defaults to "metric_tag_aggregation_estimates". Must be one of ["metric_tag_aggregation_estimates"].
    :type value: str
    """

    allowed_values = {
        "metric_tag_aggregation_estimates",
    }
    METRIC_TAG_AGGREGATION_ESTIMATES: ClassVar["MetricTagAggregationEstimateType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MetricTagAggregationEstimateType.METRIC_TAG_AGGREGATION_ESTIMATES = MetricTagAggregationEstimateType(
    "metric_tag_aggregation_estimates"
)
