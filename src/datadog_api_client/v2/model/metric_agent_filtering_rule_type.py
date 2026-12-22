# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MetricAgentFilteringRuleType(ModelSimple):
    """
    Agent filtering rule resource type.

    :param value: If omitted defaults to "metric_agent_filtering_rules". Must be one of ["metric_agent_filtering_rules"].
    :type value: str
    """

    allowed_values = {
        "metric_agent_filtering_rules",
    }
    METRIC_AGENT_FILTERING_RULES: ClassVar["MetricAgentFilteringRuleType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MetricAgentFilteringRuleType.METRIC_AGENT_FILTERING_RULES = MetricAgentFilteringRuleType("metric_agent_filtering_rules")
