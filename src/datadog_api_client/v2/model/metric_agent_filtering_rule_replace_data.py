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
    from datadog_api_client.v2.model.metric_agent_filtering_rule_replace_attributes import (
        MetricAgentFilteringRuleReplaceAttributes,
    )
    from datadog_api_client.v2.model.metric_agent_filtering_rule_type import MetricAgentFilteringRuleType


class MetricAgentFilteringRuleReplaceData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_agent_filtering_rule_replace_attributes import (
            MetricAgentFilteringRuleReplaceAttributes,
        )
        from datadog_api_client.v2.model.metric_agent_filtering_rule_type import MetricAgentFilteringRuleType

        return {
            "attributes": (MetricAgentFilteringRuleReplaceAttributes,),
            "id": (str,),
            "type": (MetricAgentFilteringRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: MetricAgentFilteringRuleReplaceAttributes,
        id: str,
        type: MetricAgentFilteringRuleType,
        **kwargs,
    ):
        """
        Agent filtering rule replace data.

        :param attributes: Agent filtering rule replace attributes. The name is kept when omitted.
        :type attributes: MetricAgentFilteringRuleReplaceAttributes

        :param id: Rule ID.
        :type id: str

        :param type: Agent filtering rule resource type.
        :type type: MetricAgentFilteringRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
