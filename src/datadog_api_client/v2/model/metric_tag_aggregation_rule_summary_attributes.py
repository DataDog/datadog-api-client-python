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
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_deployment_status import (
        MetricTagAggregationRuleDeploymentStatus,
    )


class MetricTagAggregationRuleSummaryAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_deployment_status import (
            MetricTagAggregationRuleDeploymentStatus,
        )

        return {
            "count": (int,),
            "deployment_status": (MetricTagAggregationRuleDeploymentStatus,),
            "rule_name": (str,),
            "updated_by": (str,),
            "updated_timestamp": (int,),
            "version": (int,),
        }

    attribute_map = {
        "count": "count",
        "deployment_status": "deployment_status",
        "rule_name": "rule_name",
        "updated_by": "updated_by",
        "updated_timestamp": "updated_timestamp",
        "version": "version",
    }

    def __init__(
        self_,
        count: int,
        deployment_status: MetricTagAggregationRuleDeploymentStatus,
        rule_name: str,
        updated_by: str,
        updated_timestamp: int,
        version: int,
        **kwargs,
    ):
        """
        Attributes of a tag aggregation rule summary.

        :param count: Number of metrics in the rule. Zero when an update removed every metric.
        :type count: int

        :param deployment_status: Deployment status of the rule to the Agents.

            * ``deployed`` : every Agent applied the latest version of the rule.
            * ``in_progress`` : the rule changed less than 5 minutes ago and some Agents haven't applied it yet.
            * ``partially_deployed`` : some Agents still hadn't applied the rule 5 minutes after it changed.
            * ``unknown`` : the deployment status couldn't be retrieved.
        :type deployment_status: MetricTagAggregationRuleDeploymentStatus

        :param rule_name: Name of the tag aggregation rule.
        :type rule_name: str

        :param updated_by: Handle of the user who last updated the rule.
        :type updated_by: str

        :param updated_timestamp: When the rule was last updated in Unix seconds.
        :type updated_timestamp: int

        :param version: Version of the tag aggregation rule.
        :type version: int
        """
        super().__init__(kwargs)

        self_.count = count
        self_.deployment_status = deployment_status
        self_.rule_name = rule_name
        self_.updated_by = updated_by
        self_.updated_timestamp = updated_timestamp
        self_.version = version
