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
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_metric_attributes import (
        MetricTagAggregationRuleMetricAttributes,
    )
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_metric_type import MetricTagAggregationRuleMetricType


class MetricTagAggregationRuleMetric(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_metric_attributes import (
            MetricTagAggregationRuleMetricAttributes,
        )
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_metric_type import (
            MetricTagAggregationRuleMetricType,
        )

        return {
            "attributes": (MetricTagAggregationRuleMetricAttributes,),
            "id": (str,),
            "type": (MetricTagAggregationRuleMetricType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: MetricTagAggregationRuleMetricAttributes,
        id: str,
        type: MetricTagAggregationRuleMetricType,
        **kwargs,
    ):
        """
        Metric in a tag aggregation rule.

        :param attributes: Attributes of a metric in a tag aggregation rule.
        :type attributes: MetricTagAggregationRuleMetricAttributes

        :param id: Metric name.
        :type id: str

        :param type: Tag aggregation rule metric resource type.
        :type type: MetricTagAggregationRuleMetricType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
