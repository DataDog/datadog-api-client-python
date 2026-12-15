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
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_metric import MetricTagAggregationRuleMetric
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_page_links import MetricTagAggregationRulePageLinks
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_meta import MetricTagAggregationRuleMeta


class MetricTagAggregationRuleResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_metric import MetricTagAggregationRuleMetric
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_page_links import MetricTagAggregationRulePageLinks
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_meta import MetricTagAggregationRuleMeta

        return {
            "data": ([MetricTagAggregationRuleMetric],),
            "links": (MetricTagAggregationRulePageLinks,),
            "meta": (MetricTagAggregationRuleMeta,),
        }

    attribute_map = {
        "data": "data",
        "links": "links",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[MetricTagAggregationRuleMetric],
        links: MetricTagAggregationRulePageLinks,
        meta: MetricTagAggregationRuleMeta,
        **kwargs,
    ):
        """
        A tag aggregation rule: a page of its metrics, with the rule in meta.

        :param data: Metrics in the rule.
        :type data: [MetricTagAggregationRuleMetric]

        :param links: Pagination links.
        :type links: MetricTagAggregationRulePageLinks

        :param meta: Tag aggregation rule metadata.
        :type meta: MetricTagAggregationRuleMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.links = links
        self_.meta = meta
