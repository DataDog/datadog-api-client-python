# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MetricFilteringRuleSort(ModelSimple):
    """
    Sort order of a filtering rule list. Prefix with `-` for descending order.

    :param value: If omitted defaults to "-modified_at". Must be one of ["-modified_at", "modified_at", "name", "-name"].
    :type value: str
    """

    allowed_values = {
        "-modified_at",
        "modified_at",
        "name",
        "-name",
    }
    MODIFIED_AT_DESCENDING: ClassVar["MetricFilteringRuleSort"]
    MODIFIED_AT_ASCENDING: ClassVar["MetricFilteringRuleSort"]
    NAME_ASCENDING: ClassVar["MetricFilteringRuleSort"]
    NAME_DESCENDING: ClassVar["MetricFilteringRuleSort"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MetricFilteringRuleSort.MODIFIED_AT_DESCENDING = MetricFilteringRuleSort("-modified_at")
MetricFilteringRuleSort.MODIFIED_AT_ASCENDING = MetricFilteringRuleSort("modified_at")
MetricFilteringRuleSort.NAME_ASCENDING = MetricFilteringRuleSort("name")
MetricFilteringRuleSort.NAME_DESCENDING = MetricFilteringRuleSort("-name")
