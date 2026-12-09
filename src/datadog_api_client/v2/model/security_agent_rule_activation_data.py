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
    from datadog_api_client.v2.model.security_agent_rule_activation_attributes import (
        SecurityAgentRuleActivationAttributes,
    )
    from datadog_api_client.v2.model.security_agent_rule_activation_type import SecurityAgentRuleActivationType


class SecurityAgentRuleActivationData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_rule_activation_attributes import (
            SecurityAgentRuleActivationAttributes,
        )
        from datadog_api_client.v2.model.security_agent_rule_activation_type import SecurityAgentRuleActivationType

        return {
            "attributes": (SecurityAgentRuleActivationAttributes,),
            "id": (str,),
            "type": (SecurityAgentRuleActivationType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentRuleActivationAttributes,
        id: str,
        type: SecurityAgentRuleActivationType,
        **kwargs,
    ):
        """
        Detection rule activation resource object.

        :param attributes: Activation status and compatibility metadata for a Cloud SIEM detection rule.
        :type attributes: SecurityAgentRuleActivationAttributes

        :param id: The Cloud SIEM detection rule ID.
        :type id: str

        :param type: Resource type for a Bits Security Analyst detection rule activation.
        :type type: SecurityAgentRuleActivationType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
