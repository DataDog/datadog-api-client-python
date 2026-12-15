# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MetricTagAggregationRuleType(ModelSimple):
    """
    Tag aggregation rule resource type.

    :param value: If omitted defaults to "metric_tag_aggregation_rules". Must be one of ["metric_tag_aggregation_rules"].
    :type value: str
    """

    allowed_values = {
        "metric_tag_aggregation_rules",
    }
    METRIC_TAG_AGGREGATION_RULES: ClassVar["MetricTagAggregationRuleType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MetricTagAggregationRuleType.METRIC_TAG_AGGREGATION_RULES = MetricTagAggregationRuleType("metric_tag_aggregation_rules")
