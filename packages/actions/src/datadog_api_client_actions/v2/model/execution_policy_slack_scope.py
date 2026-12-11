# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_actions.v2.model.execution_policy_slack_scope_rule import ExecutionPolicySlackScopeRule


class ExecutionPolicySlackScope(ModelNormal):
    validations = {
        "rules": {
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.execution_policy_slack_scope_rule import ExecutionPolicySlackScopeRule

        return {
            "rules": ([ExecutionPolicySlackScopeRule],),
        }

    attribute_map = {
        "rules": "rules",
    }

    def __init__(self_, rules: List[ExecutionPolicySlackScopeRule], **kwargs):
        """
        Restricts the policy to specific Slack private channel names.

        :param rules: The Slack scope rules.
        :type rules: [ExecutionPolicySlackScopeRule]
        """
        super().__init__(kwargs)

        self_.rules = rules
