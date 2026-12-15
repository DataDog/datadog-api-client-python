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
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_create_attributes import (
        MetricTagAggregationRuleCreateAttributes,
    )
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_type import MetricTagAggregationRuleType


class MetricTagAggregationRuleCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_create_attributes import (
            MetricTagAggregationRuleCreateAttributes,
        )
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_type import MetricTagAggregationRuleType

        return {
            "attributes": (MetricTagAggregationRuleCreateAttributes,),
            "type": (MetricTagAggregationRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: MetricTagAggregationRuleCreateAttributes, type: MetricTagAggregationRuleType, **kwargs
    ):
        """
        Tag aggregation rule create data.

        :param attributes: Tag aggregation rule create attributes.
        :type attributes: MetricTagAggregationRuleCreateAttributes

        :param type: Tag aggregation rule resource type.
        :type type: MetricTagAggregationRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
