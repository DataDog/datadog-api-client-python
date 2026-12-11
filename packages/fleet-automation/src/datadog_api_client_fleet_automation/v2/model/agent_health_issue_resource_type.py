# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AgentHealthIssueResourceType(ModelSimple):
    """
    The Agent Health issue resource type.

    :param value: If omitted defaults to "agent_health_issues". Must be one of ["agent_health_issues"].
    :type value: str
    """

    allowed_values = {
        "agent_health_issues",
    }
    AGENT_HEALTH_ISSUES: ClassVar["AgentHealthIssueResourceType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AgentHealthIssueResourceType.AGENT_HEALTH_ISSUES = AgentHealthIssueResourceType("agent_health_issues")
