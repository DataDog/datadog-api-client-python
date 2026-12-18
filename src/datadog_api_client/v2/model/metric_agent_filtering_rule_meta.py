# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.metric_agent_filtering_deployment_failure import (
        MetricAgentFilteringDeploymentFailure,
    )
    from datadog_api_client.v2.model.metric_filtering_pagination import MetricFilteringPagination


class MetricAgentFilteringRuleMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_agent_filtering_deployment_failure import (
            MetricAgentFilteringDeploymentFailure,
        )
        from datadog_api_client.v2.model.metric_filtering_pagination import MetricFilteringPagination

        return {
            "agent_coverage_percent": (int,),
            "agents_with_latest_rule_count": (int,),
            "deployment_failure": (MetricAgentFilteringDeploymentFailure,),
            "deployment_status": (str,),
            "enforcement": (str,),
            "modified_at": (datetime,),
            "modified_by_handle": (str, none_type),
            "name": (str,),
            "page": (MetricFilteringPagination,),
            "total_agent_count": (int,),
            "version": (int,),
        }

    attribute_map = {
        "agent_coverage_percent": "agent_coverage_percent",
        "agents_with_latest_rule_count": "agents_with_latest_rule_count",
        "deployment_failure": "deployment_failure",
        "deployment_status": "deployment_status",
        "enforcement": "enforcement",
        "modified_at": "modified_at",
        "modified_by_handle": "modified_by_handle",
        "name": "name",
        "page": "page",
        "total_agent_count": "total_agent_count",
        "version": "version",
    }

    def __init__(
        self_,
        agent_coverage_percent: int,
        agents_with_latest_rule_count: int,
        deployment_failure: MetricAgentFilteringDeploymentFailure,
        deployment_status: str,
        enforcement: str,
        modified_at: datetime,
        modified_by_handle: Union[str, none_type],
        name: str,
        page: MetricFilteringPagination,
        total_agent_count: int,
        version: int,
        **kwargs,
    ):
        """
        Agent filtering rule metadata.

        :param agent_coverage_percent: Percentage of Agents with the latest rule.
        :type agent_coverage_percent: int

        :param agents_with_latest_rule_count: Number of Agents with the latest rule.
        :type agents_with_latest_rule_count: int

        :param deployment_failure: Agent deployment failure information.
        :type deployment_failure: MetricAgentFilteringDeploymentFailure

        :param deployment_status: Deployment status of the Agent rule.
        :type deployment_status: str

        :param enforcement: Where the rule is enforced: ``agent`` or ``server``.
        :type enforcement: str

        :param modified_at: Time the rule was last modified.
        :type modified_at: datetime

        :param modified_by_handle: Handle of the user who last modified the rule.
        :type modified_by_handle: str, none_type

        :param name: Name of the filtering rule.
        :type name: str

        :param page: Pagination information.
        :type page: MetricFilteringPagination

        :param total_agent_count: Total number of Agents.
        :type total_agent_count: int

        :param version: Version of the filtering rule.
        :type version: int
        """
        super().__init__(kwargs)

        self_.agent_coverage_percent = agent_coverage_percent
        self_.agents_with_latest_rule_count = agents_with_latest_rule_count
        self_.deployment_failure = deployment_failure
        self_.deployment_status = deployment_status
        self_.enforcement = enforcement
        self_.modified_at = modified_at
        self_.modified_by_handle = modified_by_handle
        self_.name = name
        self_.page = page
        self_.total_agent_count = total_agent_count
        self_.version = version
