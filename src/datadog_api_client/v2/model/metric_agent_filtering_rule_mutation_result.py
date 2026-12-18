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
    from datadog_api_client.v2.model.metric_filtering_rule_mutation_attributes import (
        MetricFilteringRuleMutationAttributes,
    )
    from datadog_api_client.v2.model.metric_agent_filtering_rule_type import MetricAgentFilteringRuleType


class MetricAgentFilteringRuleMutationResult(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_filtering_rule_mutation_attributes import (
            MetricFilteringRuleMutationAttributes,
        )
        from datadog_api_client.v2.model.metric_agent_filtering_rule_type import MetricAgentFilteringRuleType

        return {
            "attributes": (MetricFilteringRuleMutationAttributes,),
            "id": (str,),
            "type": (MetricAgentFilteringRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: MetricFilteringRuleMutationAttributes, id: str, type: MetricAgentFilteringRuleType, **kwargs
    ):
        """
        Agent filtering rule mutation result.

        :param attributes: Result of a create, replace, or update of a filtering rule.
        :type attributes: MetricFilteringRuleMutationAttributes

        :param id: Rule ID.
        :type id: str

        :param type: Agent filtering rule resource type.
        :type type: MetricAgentFilteringRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
