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
    from datadog_api_client.v2.model.security_agent_detection_rule_attributes import (
        SecurityAgentDetectionRuleAttributes,
    )
    from datadog_api_client.v2.model.security_agent_detection_rule_type import SecurityAgentDetectionRuleType


class SecurityAgentDetectionRuleData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_detection_rule_attributes import (
            SecurityAgentDetectionRuleAttributes,
        )
        from datadog_api_client.v2.model.security_agent_detection_rule_type import SecurityAgentDetectionRuleType

        return {
            "attributes": (SecurityAgentDetectionRuleAttributes,),
            "id": (str,),
            "type": (SecurityAgentDetectionRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: SecurityAgentDetectionRuleAttributes, id: str, type: SecurityAgentDetectionRuleType, **kwargs
    ):
        """
        A detection rule's Bits Security Analyst setting.

        :param attributes: A detection rule's Bits Security Analyst setting.
        :type attributes: SecurityAgentDetectionRuleAttributes

        :param id: The ID of the detection rule.
        :type id: str

        :param type: The type of the resource. Always ``security_agent_detection_rule``.
        :type type: SecurityAgentDetectionRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
