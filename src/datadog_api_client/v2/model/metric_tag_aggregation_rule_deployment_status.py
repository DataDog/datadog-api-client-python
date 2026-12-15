# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MetricTagAggregationRuleDeploymentStatus(ModelSimple):
    """
    Deployment status of the rule to the Agents.
        - `deployed`: every Agent applied the latest version of the rule.
        - `in_progress`: the rule changed less than 5 minutes ago and some Agents haven't applied it yet.
        - `partially_deployed`: some Agents still hadn't applied the rule 5 minutes after it changed.
        - `unknown`: the deployment status couldn't be retrieved.

    :param value: Must be one of ["deployed", "in_progress", "partially_deployed", "unknown"].
    :type value: str
    """

    allowed_values = {
        "deployed",
        "in_progress",
        "partially_deployed",
        "unknown",
    }
    DEPLOYED: ClassVar["MetricTagAggregationRuleDeploymentStatus"]
    IN_PROGRESS: ClassVar["MetricTagAggregationRuleDeploymentStatus"]
    PARTIALLY_DEPLOYED: ClassVar["MetricTagAggregationRuleDeploymentStatus"]
    UNKNOWN: ClassVar["MetricTagAggregationRuleDeploymentStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MetricTagAggregationRuleDeploymentStatus.DEPLOYED = MetricTagAggregationRuleDeploymentStatus("deployed")
MetricTagAggregationRuleDeploymentStatus.IN_PROGRESS = MetricTagAggregationRuleDeploymentStatus("in_progress")
MetricTagAggregationRuleDeploymentStatus.PARTIALLY_DEPLOYED = MetricTagAggregationRuleDeploymentStatus(
    "partially_deployed"
)
MetricTagAggregationRuleDeploymentStatus.UNKNOWN = MetricTagAggregationRuleDeploymentStatus("unknown")
