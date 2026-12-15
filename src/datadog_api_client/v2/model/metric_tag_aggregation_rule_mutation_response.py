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
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_summary import MetricTagAggregationRuleSummary
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_mutation_meta import (
        MetricTagAggregationRuleMutationMeta,
    )


class MetricTagAggregationRuleMutationResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_summary import MetricTagAggregationRuleSummary
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_mutation_meta import (
            MetricTagAggregationRuleMutationMeta,
        )

        return {
            "data": (MetricTagAggregationRuleSummary,),
            "meta": (MetricTagAggregationRuleMutationMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: MetricTagAggregationRuleSummary, meta: MetricTagAggregationRuleMutationMeta, **kwargs):
        """
        Tag aggregation rule mutation response.

        :param data: Tag aggregation rule summary.
        :type data: MetricTagAggregationRuleSummary

        :param meta: Metrics skipped by a create or update of a tag aggregation rule. Counts and messages are omitted when no metric was skipped for that reason.
        :type meta: MetricTagAggregationRuleMutationMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
