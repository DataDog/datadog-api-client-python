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
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_deployment_failure import (
        MetricTagAggregationRuleDeploymentFailure,
    )
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_deployment_status import (
        MetricTagAggregationRuleDeploymentStatus,
    )
    from datadog_api_client.v2.model.metric_tag_aggregation_rule_pagination import MetricTagAggregationRulePagination


class MetricTagAggregationRuleMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_deployment_failure import (
            MetricTagAggregationRuleDeploymentFailure,
        )
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_deployment_status import (
            MetricTagAggregationRuleDeploymentStatus,
        )
        from datadog_api_client.v2.model.metric_tag_aggregation_rule_pagination import (
            MetricTagAggregationRulePagination,
        )

        return {
            "agent_coverage_percent": (int,),
            "agents_with_latest_rule_count": (int,),
            "deployment_failure": (MetricTagAggregationRuleDeploymentFailure,),
            "deployment_status": (MetricTagAggregationRuleDeploymentStatus,),
            "page": (MetricTagAggregationRulePagination,),
            "rule_name": (str,),
            "total_agent_count": (int,),
            "updated_by": (str,),
            "updated_timestamp": (int,),
        }

    attribute_map = {
        "agent_coverage_percent": "agent_coverage_percent",
        "agents_with_latest_rule_count": "agents_with_latest_rule_count",
        "deployment_failure": "deployment_failure",
        "deployment_status": "deployment_status",
        "page": "page",
        "rule_name": "rule_name",
        "total_agent_count": "total_agent_count",
        "updated_by": "updated_by",
        "updated_timestamp": "updated_timestamp",
    }

    def __init__(
        self_,
        agent_coverage_percent: int,
        agents_with_latest_rule_count: int,
        deployment_failure: MetricTagAggregationRuleDeploymentFailure,
        deployment_status: MetricTagAggregationRuleDeploymentStatus,
        page: MetricTagAggregationRulePagination,
        rule_name: str,
        total_agent_count: int,
        updated_by: str,
        updated_timestamp: int,
        **kwargs,
    ):
        """
        Tag aggregation rule metadata.

        :param agent_coverage_percent: Percentage of Agents with the latest rule.
        :type agent_coverage_percent: int

        :param agents_with_latest_rule_count: Number of Agents with the latest rule.
        :type agents_with_latest_rule_count: int

        :param deployment_failure: Agent deployment failure information.
        :type deployment_failure: MetricTagAggregationRuleDeploymentFailure

        :param deployment_status: Deployment status of the rule to the Agents.

            * ``deployed`` : every Agent applied the latest version of the rule.
            * ``in_progress`` : the rule changed less than 5 minutes ago and some Agents haven't applied it yet.
            * ``partially_deployed`` : some Agents still hadn't applied the rule 5 minutes after it changed.
            * ``unknown`` : the deployment status couldn't be retrieved.
        :type deployment_status: MetricTagAggregationRuleDeploymentStatus

        :param page: Pagination information.
        :type page: MetricTagAggregationRulePagination

        :param rule_name: Name of the tag aggregation rule.
        :type rule_name: str

        :param total_agent_count: Total number of Agents.
        :type total_agent_count: int

        :param updated_by: Handle of the user who last updated the rule.
        :type updated_by: str

        :param updated_timestamp: When the rule was last updated in Unix seconds.
        :type updated_timestamp: int
        """
        super().__init__(kwargs)

        self_.agent_coverage_percent = agent_coverage_percent
        self_.agents_with_latest_rule_count = agents_with_latest_rule_count
        self_.deployment_failure = deployment_failure
        self_.deployment_status = deployment_status
        self_.page = page
        self_.rule_name = rule_name
        self_.total_agent_count = total_agent_count
        self_.updated_by = updated_by
        self_.updated_timestamp = updated_timestamp
