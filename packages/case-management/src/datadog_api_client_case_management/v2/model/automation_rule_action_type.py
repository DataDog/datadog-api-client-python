# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AutomationRuleActionType(ModelSimple):
    """
    The type of automated action to perform when the rule triggers. `EXECUTE_WORKFLOW` runs a Datadog workflow; `ASSIGN_AGENT` assigns an AI agent to the work item; `ROUTE_TO_INTEGRATION` routes the work item to a third-party ticket using an integration template.

    :param value: Must be one of ["EXECUTE_WORKFLOW", "ASSIGN_AGENT", "ROUTE_TO_INTEGRATION"].
    :type value: str
    """

    allowed_values = {
        "EXECUTE_WORKFLOW",
        "ASSIGN_AGENT",
        "ROUTE_TO_INTEGRATION",
    }
    EXECUTE_WORKFLOW: ClassVar["AutomationRuleActionType"]
    ASSIGN_AGENT: ClassVar["AutomationRuleActionType"]
    ROUTE_TO_INTEGRATION: ClassVar["AutomationRuleActionType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AutomationRuleActionType.EXECUTE_WORKFLOW = AutomationRuleActionType("EXECUTE_WORKFLOW")
AutomationRuleActionType.ASSIGN_AGENT = AutomationRuleActionType("ASSIGN_AGENT")
AutomationRuleActionType.ROUTE_TO_INTEGRATION = AutomationRuleActionType("ROUTE_TO_INTEGRATION")
