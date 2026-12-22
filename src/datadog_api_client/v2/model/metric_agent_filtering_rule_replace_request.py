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
    from datadog_api_client.v2.model.metric_agent_filtering_rule_replace_data import MetricAgentFilteringRuleReplaceData


class MetricAgentFilteringRuleReplaceRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_agent_filtering_rule_replace_data import (
            MetricAgentFilteringRuleReplaceData,
        )

        return {
            "data": (MetricAgentFilteringRuleReplaceData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: MetricAgentFilteringRuleReplaceData, **kwargs):
        """
        Agent filtering rule replace request.

        :param data: Agent filtering rule replace data.
        :type data: MetricAgentFilteringRuleReplaceData
        """
        super().__init__(kwargs)

        self_.data = data
