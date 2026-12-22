# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MetricAgentFilteringEntryType(ModelSimple):
    """
    Agent filtering entry type.

    :param value: Must be one of ["metric_agent_filtering_metric_names", "metric_agent_filtering_prefixes", "metric_agent_filtering_except_prefixes", "metric_agent_filtering_except_metric_names"].
    :type value: str
    """

    allowed_values = {
        "metric_agent_filtering_metric_names",
        "metric_agent_filtering_prefixes",
        "metric_agent_filtering_except_prefixes",
        "metric_agent_filtering_except_metric_names",
    }
    METRIC_AGENT_FILTERING_METRIC_NAMES: ClassVar["MetricAgentFilteringEntryType"]
    METRIC_AGENT_FILTERING_PREFIXES: ClassVar["MetricAgentFilteringEntryType"]
    METRIC_AGENT_FILTERING_EXCEPT_PREFIXES: ClassVar["MetricAgentFilteringEntryType"]
    METRIC_AGENT_FILTERING_EXCEPT_METRIC_NAMES: ClassVar["MetricAgentFilteringEntryType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MetricAgentFilteringEntryType.METRIC_AGENT_FILTERING_METRIC_NAMES = MetricAgentFilteringEntryType(
    "metric_agent_filtering_metric_names"
)
MetricAgentFilteringEntryType.METRIC_AGENT_FILTERING_PREFIXES = MetricAgentFilteringEntryType(
    "metric_agent_filtering_prefixes"
)
MetricAgentFilteringEntryType.METRIC_AGENT_FILTERING_EXCEPT_PREFIXES = MetricAgentFilteringEntryType(
    "metric_agent_filtering_except_prefixes"
)
MetricAgentFilteringEntryType.METRIC_AGENT_FILTERING_EXCEPT_METRIC_NAMES = MetricAgentFilteringEntryType(
    "metric_agent_filtering_except_metric_names"
)
