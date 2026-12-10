# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_rule_activation_bulk_item import SecurityAgentRuleActivationBulkItem


class SecurityAgentRuleActivationsBulkUpdateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_rule_activation_bulk_item import (
            SecurityAgentRuleActivationBulkItem,
        )

        return {
            "rules": ([SecurityAgentRuleActivationBulkItem],),
        }

    attribute_map = {
        "rules": "rules",
    }

    def __init__(self_, rules: List[SecurityAgentRuleActivationBulkItem], **kwargs):
        """
        Attributes for bulk updating detection rule activations.

        :param rules: List of detection rules and their desired activation states.
        :type rules: [SecurityAgentRuleActivationBulkItem]
        """
        super().__init__(kwargs)

        self_.rules = rules
