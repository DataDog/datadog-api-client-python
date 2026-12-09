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
    from datadog_api_client.v2.model.security_agent_rule_activation_update_attributes import (
        SecurityAgentRuleActivationUpdateAttributes,
    )
    from datadog_api_client.v2.model.security_agent_rule_activation_type import SecurityAgentRuleActivationType


class SecurityAgentRuleActivationUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_rule_activation_update_attributes import (
            SecurityAgentRuleActivationUpdateAttributes,
        )
        from datadog_api_client.v2.model.security_agent_rule_activation_type import SecurityAgentRuleActivationType

        return {
            "attributes": (SecurityAgentRuleActivationUpdateAttributes,),
            "type": (SecurityAgentRuleActivationType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: SecurityAgentRuleActivationUpdateAttributes, type: SecurityAgentRuleActivationType, **kwargs
    ):
        """
        Request data object for setting a single detection rule activation.

        :param attributes: Attributes for setting a single detection rule activation.
        :type attributes: SecurityAgentRuleActivationUpdateAttributes

        :param type: Resource type for a Bits Security Analyst detection rule activation.
        :type type: SecurityAgentRuleActivationType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
