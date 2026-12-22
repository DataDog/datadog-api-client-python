# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MetricServerFilteringRuleType(ModelSimple):
    """
    Server filtering rule resource type.

    :param value: If omitted defaults to "metric_server_filtering_rules". Must be one of ["metric_server_filtering_rules"].
    :type value: str
    """

    allowed_values = {
        "metric_server_filtering_rules",
    }
    METRIC_SERVER_FILTERING_RULES: ClassVar["MetricServerFilteringRuleType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MetricServerFilteringRuleType.METRIC_SERVER_FILTERING_RULES = MetricServerFilteringRuleType(
    "metric_server_filtering_rules"
)
