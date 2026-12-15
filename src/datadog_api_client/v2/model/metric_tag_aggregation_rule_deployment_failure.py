# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class MetricTagAggregationRuleDeploymentFailure(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "failed_agent_count": (int,),
            "failure_message": (str,),
        }

    attribute_map = {
        "failed_agent_count": "failed_agent_count",
        "failure_message": "failure_message",
    }

    def __init__(self_, failed_agent_count: int, failure_message: str, **kwargs):
        """
        Agent deployment failure information.

        :param failed_agent_count: Number of Agents that failed to apply the rule.
        :type failed_agent_count: int

        :param failure_message: Failure message.
        :type failure_message: str
        """
        super().__init__(kwargs)

        self_.failed_agent_count = failed_agent_count
        self_.failure_message = failure_message
