# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AutomationRuleActionIntegrationType(ModelSimple):
    """
    Target third-party integration type for a `ROUTE_TO_INTEGRATION` action. Derived server-side from the referenced integration template.

    :param value: Must be one of ["JIRA", "SERVICENOW", "LINEAR"].
    :type value: str
    """

    allowed_values = {
        "JIRA",
        "SERVICENOW",
        "LINEAR",
    }
    JIRA: ClassVar["AutomationRuleActionIntegrationType"]
    SERVICENOW: ClassVar["AutomationRuleActionIntegrationType"]
    LINEAR: ClassVar["AutomationRuleActionIntegrationType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AutomationRuleActionIntegrationType.JIRA = AutomationRuleActionIntegrationType("JIRA")
AutomationRuleActionIntegrationType.SERVICENOW = AutomationRuleActionIntegrationType("SERVICENOW")
AutomationRuleActionIntegrationType.LINEAR = AutomationRuleActionIntegrationType("LINEAR")
