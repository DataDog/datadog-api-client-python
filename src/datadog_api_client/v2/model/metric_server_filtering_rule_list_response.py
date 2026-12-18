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
    from datadog_api_client.v2.model.metric_server_filtering_rule_summary import MetricServerFilteringRuleSummary
    from datadog_api_client.v2.model.metric_filtering_page_links import MetricFilteringPageLinks
    from datadog_api_client.v2.model.metric_filtering_page_meta import MetricFilteringPageMeta


class MetricServerFilteringRuleListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_server_filtering_rule_summary import MetricServerFilteringRuleSummary
        from datadog_api_client.v2.model.metric_filtering_page_links import MetricFilteringPageLinks
        from datadog_api_client.v2.model.metric_filtering_page_meta import MetricFilteringPageMeta

        return {
            "data": ([MetricServerFilteringRuleSummary],),
            "links": (MetricFilteringPageLinks,),
            "meta": (MetricFilteringPageMeta,),
        }

    attribute_map = {
        "data": "data",
        "links": "links",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[MetricServerFilteringRuleSummary],
        links: MetricFilteringPageLinks,
        meta: MetricFilteringPageMeta,
        **kwargs,
    ):
        """
        List of Server filtering rule summaries.

        :param data: Filtering rule summaries.
        :type data: [MetricServerFilteringRuleSummary]

        :param links: Pagination links.
        :type links: MetricFilteringPageLinks

        :param meta: Pagination metadata.
        :type meta: MetricFilteringPageMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.links = links
        self_.meta = meta
