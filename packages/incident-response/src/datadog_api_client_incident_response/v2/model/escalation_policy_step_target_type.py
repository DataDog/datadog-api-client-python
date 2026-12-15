# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class EscalationPolicyStepTargetType(ModelSimple):
    """
    Specifies the type of escalation target: `users`, `schedules`, `teams`, or `agent`. The `agent` target is in preview and is subject to change. Contact [Datadog Support](https://docs.datadoghq.com/help/) for access. An agent must be the only target in the first step and must be followed by a human escalation step.

    :param value: Must be one of ["users", "schedules", "teams", "agent"].
    :type value: str
    """

    allowed_values = {
        "users",
        "schedules",
        "teams",
        "agent",
    }
    USERS: ClassVar["EscalationPolicyStepTargetType"]
    SCHEDULES: ClassVar["EscalationPolicyStepTargetType"]
    TEAMS: ClassVar["EscalationPolicyStepTargetType"]
    AGENT: ClassVar["EscalationPolicyStepTargetType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


EscalationPolicyStepTargetType.USERS = EscalationPolicyStepTargetType("users")
EscalationPolicyStepTargetType.SCHEDULES = EscalationPolicyStepTargetType("schedules")
EscalationPolicyStepTargetType.TEAMS = EscalationPolicyStepTargetType("teams")
EscalationPolicyStepTargetType.AGENT = EscalationPolicyStepTargetType("agent")
