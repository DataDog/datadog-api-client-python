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
    from datadog_api_client.v2.model.metric_agent_filtering_rule_entry import MetricAgentFilteringRuleEntry
    from datadog_api_client.v2.model.metric_filtering_page_links import MetricFilteringPageLinks
    from datadog_api_client.v2.model.metric_agent_filtering_rule_meta import MetricAgentFilteringRuleMeta


class MetricAgentFilteringRuleResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_agent_filtering_rule_entry import MetricAgentFilteringRuleEntry
        from datadog_api_client.v2.model.metric_filtering_page_links import MetricFilteringPageLinks
        from datadog_api_client.v2.model.metric_agent_filtering_rule_meta import MetricAgentFilteringRuleMeta

        return {
            "data": ([MetricAgentFilteringRuleEntry],),
            "links": (MetricFilteringPageLinks,),
            "meta": (MetricAgentFilteringRuleMeta,),
        }

    attribute_map = {
        "data": "data",
        "links": "links",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[MetricAgentFilteringRuleEntry],
        links: MetricFilteringPageLinks,
        meta: MetricAgentFilteringRuleMeta,
        **kwargs,
    ):
        """
        An Agent filtering rule: a page of its entries, with the rule in meta.

        :param data: Rule entries.
        :type data: [MetricAgentFilteringRuleEntry]

        :param links: Pagination links.
        :type links: MetricFilteringPageLinks

        :param meta: Agent filtering rule metadata.
        :type meta: MetricAgentFilteringRuleMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.links = links
        self_.meta = meta
