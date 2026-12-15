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
    from datadog_api_client_actions.v2.model.execution_policy_aws_scope_rule import ExecutionPolicyAWSScopeRule


class ExecutionPolicyAWSScope(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.execution_policy_aws_scope_rule import ExecutionPolicyAWSScopeRule

        return {
            "rules": ([ExecutionPolicyAWSScopeRule],),
        }

    attribute_map = {
        "rules": "rules",
    }

    def __init__(self_, rules: List[ExecutionPolicyAWSScopeRule], **kwargs):
        """
        Restricts the policy to specific AWS regions.

        :param rules: The AWS scope rules.
        :type rules: [ExecutionPolicyAWSScopeRule]
        """
        super().__init__(kwargs)

        self_.rules = rules
