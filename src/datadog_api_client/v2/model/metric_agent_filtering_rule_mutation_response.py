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
    from datadog_api_client.v2.model.metric_agent_filtering_rule_mutation_result import (
        MetricAgentFilteringRuleMutationResult,
    )


class MetricAgentFilteringRuleMutationResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_agent_filtering_rule_mutation_result import (
            MetricAgentFilteringRuleMutationResult,
        )

        return {
            "data": (MetricAgentFilteringRuleMutationResult,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: MetricAgentFilteringRuleMutationResult, **kwargs):
        """
        Agent filtering rule mutation response.

        :param data: Agent filtering rule mutation result.
        :type data: MetricAgentFilteringRuleMutationResult
        """
        super().__init__(kwargs)

        self_.data = data
