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
    from datadog_api_client.v2.model.metric_server_filtering_rule_entry import MetricServerFilteringRuleEntry
    from datadog_api_client.v2.model.metric_filtering_page_links import MetricFilteringPageLinks
    from datadog_api_client.v2.model.metric_server_filtering_rule_meta import MetricServerFilteringRuleMeta


class MetricServerFilteringRuleResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_server_filtering_rule_entry import MetricServerFilteringRuleEntry
        from datadog_api_client.v2.model.metric_filtering_page_links import MetricFilteringPageLinks
        from datadog_api_client.v2.model.metric_server_filtering_rule_meta import MetricServerFilteringRuleMeta

        return {
            "data": ([MetricServerFilteringRuleEntry],),
            "links": (MetricFilteringPageLinks,),
            "meta": (MetricServerFilteringRuleMeta,),
        }

    attribute_map = {
        "data": "data",
        "links": "links",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[MetricServerFilteringRuleEntry],
        links: MetricFilteringPageLinks,
        meta: MetricServerFilteringRuleMeta,
        **kwargs,
    ):
        """
        A Server filtering rule: a page of its entries, with the rule in meta.

        :param data: Rule entries.
        :type data: [MetricServerFilteringRuleEntry]

        :param links: Pagination links.
        :type links: MetricFilteringPageLinks

        :param meta: Server filtering rule metadata.
        :type meta: MetricServerFilteringRuleMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.links = links
        self_.meta = meta
