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
    from datadog_api_client.v2.model.cloud_workload_security_agent_policy_rule_status import (
        CloudWorkloadSecurityAgentPolicyRuleStatus,
    )


class CloudWorkloadSecurityAgentPolicyRuleStatusUpdate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.cloud_workload_security_agent_policy_rule_status import (
            CloudWorkloadSecurityAgentPolicyRuleStatus,
        )

        return {
            "id": (str,),
            "status": (CloudWorkloadSecurityAgentPolicyRuleStatus,),
        }

    attribute_map = {
        "id": "id",
        "status": "status",
    }

    def __init__(self_, id: str, status: CloudWorkloadSecurityAgentPolicyRuleStatus, **kwargs):
        """
        The new status of a rule in the policy

        :param id: The ID of the Agent rule
        :type id: str

        :param status: The status of the rule in the policy. Setting ``blocking`` , or enabling a rule that has a ``kill`` or
            ``network_filter`` action,
            requires the ``security_monitoring_cws_agent_rules_actions`` permission.
        :type status: CloudWorkloadSecurityAgentPolicyRuleStatus
        """
        super().__init__(kwargs)

        self_.id = id
        self_.status = status
