# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CloudWorkloadSecurityAgentPolicyRuleStatus(ModelSimple):
    """
    The status of the rule in the policy. Setting `blocking`, or enabling a rule that has a `kill` or
        `network_filter` action,
        requires the `security_monitoring_cws_agent_rules_actions` permission.

    :param value: Must be one of ["monitoring", "disabled", "blocking"].
    :type value: str
    """

    allowed_values = {
        "monitoring",
        "disabled",
        "blocking",
    }
    MONITORING: ClassVar["CloudWorkloadSecurityAgentPolicyRuleStatus"]
    DISABLED: ClassVar["CloudWorkloadSecurityAgentPolicyRuleStatus"]
    BLOCKING: ClassVar["CloudWorkloadSecurityAgentPolicyRuleStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CloudWorkloadSecurityAgentPolicyRuleStatus.MONITORING = CloudWorkloadSecurityAgentPolicyRuleStatus("monitoring")
CloudWorkloadSecurityAgentPolicyRuleStatus.DISABLED = CloudWorkloadSecurityAgentPolicyRuleStatus("disabled")
CloudWorkloadSecurityAgentPolicyRuleStatus.BLOCKING = CloudWorkloadSecurityAgentPolicyRuleStatus("blocking")
