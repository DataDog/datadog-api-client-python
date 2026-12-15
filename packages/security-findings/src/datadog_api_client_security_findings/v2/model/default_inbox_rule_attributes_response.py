# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_security_findings.v2.model.inbox_rule_action import InboxRuleAction
    from datadog_api_client_security_findings.v2.model.automation_rule_created_by import AutomationRuleCreatedBy
    from datadog_api_client_security_findings.v2.model.automation_rule_modified_by import AutomationRuleModifiedBy
    from datadog_api_client_security_findings.v2.model.automation_rule_scope import AutomationRuleScope


class DefaultInboxRuleAttributesResponse(ModelNormal):
    validations = {
        "name": {
            "max_length": 255,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.inbox_rule_action import InboxRuleAction
        from datadog_api_client_security_findings.v2.model.automation_rule_created_by import AutomationRuleCreatedBy
        from datadog_api_client_security_findings.v2.model.automation_rule_modified_by import AutomationRuleModifiedBy
        from datadog_api_client_security_findings.v2.model.automation_rule_scope import AutomationRuleScope

        return {
            "action": (InboxRuleAction,),
            "created_at": (int,),
            "created_by": (AutomationRuleCreatedBy,),
            "enabled": (bool,),
            "modified_at": (int,),
            "modified_by": (AutomationRuleModifiedBy,),
            "name": (str,),
            "rule": (AutomationRuleScope,),
        }

    attribute_map = {
        "action": "action",
        "created_at": "created_at",
        "created_by": "created_by",
        "enabled": "enabled",
        "modified_at": "modified_at",
        "modified_by": "modified_by",
        "name": "name",
        "rule": "rule",
    }

    def __init__(
        self_,
        action: InboxRuleAction,
        created_at: int,
        created_by: AutomationRuleCreatedBy,
        enabled: bool,
        modified_at: int,
        modified_by: AutomationRuleModifiedBy,
        name: str,
        rule: AutomationRuleScope,
        **kwargs,
    ):
        """
        Attributes of a default inbox rule returned by the API.

        :param action: The action to take when the inbox rule matches a finding.
        :type action: InboxRuleAction

        :param created_at: The Unix timestamp in milliseconds (UTC) when the rule definition was created. The definition is authored by Datadog.
        :type created_at: int

        :param created_by: The user or Datadog system who created the rule.
        :type created_by: AutomationRuleCreatedBy

        :param enabled: Whether the default inbox rule is enabled for the organization.
        :type enabled: bool

        :param modified_at: The Unix timestamp in milliseconds (UTC) when the rule was last modified.
        :type modified_at: int

        :param modified_by: The user or Datadog system who last modified the rule.
        :type modified_by: AutomationRuleModifiedBy

        :param name: The name of the default inbox rule.
        :type name: str

        :param rule: Defines the scope of findings to which the automation rule applies.
        :type rule: AutomationRuleScope
        """
        super().__init__(kwargs)

        self_.action = action
        self_.created_at = created_at
        self_.created_by = created_by
        self_.enabled = enabled
        self_.modified_at = modified_at
        self_.modified_by = modified_by
        self_.name = name
        self_.rule = rule
