# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MetricFilteringRuleType(ModelSimple):
    """
    Filtering rule resource type.

    :param value: Must be one of ["metric_agent_filtering_rules", "metric_server_filtering_rules"].
    :type value: str
    """

    allowed_values = {
        "metric_agent_filtering_rules",
        "metric_server_filtering_rules",
    }
    METRIC_AGENT_FILTERING_RULES: ClassVar["MetricFilteringRuleType"]
    METRIC_SERVER_FILTERING_RULES: ClassVar["MetricFilteringRuleType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MetricFilteringRuleType.METRIC_AGENT_FILTERING_RULES = MetricFilteringRuleType("metric_agent_filtering_rules")
MetricFilteringRuleType.METRIC_SERVER_FILTERING_RULES = MetricFilteringRuleType("metric_server_filtering_rules")
