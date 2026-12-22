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
    from datadog_api_client.v2.model.metric_server_filtering_rule_summary_attributes import (
        MetricServerFilteringRuleSummaryAttributes,
    )
    from datadog_api_client.v2.model.metric_filtering_rule_links import MetricFilteringRuleLinks
    from datadog_api_client.v2.model.metric_server_filtering_rule_type import MetricServerFilteringRuleType


class MetricServerFilteringRuleSummary(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_server_filtering_rule_summary_attributes import (
            MetricServerFilteringRuleSummaryAttributes,
        )
        from datadog_api_client.v2.model.metric_filtering_rule_links import MetricFilteringRuleLinks
        from datadog_api_client.v2.model.metric_server_filtering_rule_type import MetricServerFilteringRuleType

        return {
            "attributes": (MetricServerFilteringRuleSummaryAttributes,),
            "id": (str,),
            "links": (MetricFilteringRuleLinks,),
            "type": (MetricServerFilteringRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "links": "links",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: MetricServerFilteringRuleSummaryAttributes,
        id: str,
        links: MetricFilteringRuleLinks,
        type: MetricServerFilteringRuleType,
        **kwargs,
    ):
        """
        Server filtering rule summary.

        :param attributes: Attributes of a Server filtering rule summary.
        :type attributes: MetricServerFilteringRuleSummaryAttributes

        :param id: Rule ID.
        :type id: str

        :param links: Links of a filtering rule resource.
        :type links: MetricFilteringRuleLinks

        :param type: Server filtering rule resource type.
        :type type: MetricServerFilteringRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.links = links
        self_.type = type
