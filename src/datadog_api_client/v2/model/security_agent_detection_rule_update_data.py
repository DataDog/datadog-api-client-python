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
    from datadog_api_client.v2.model.security_agent_detection_rule_update_attributes import (
        SecurityAgentDetectionRuleUpdateAttributes,
    )
    from datadog_api_client.v2.model.security_agent_detection_rule_type import SecurityAgentDetectionRuleType


class SecurityAgentDetectionRuleUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_detection_rule_update_attributes import (
            SecurityAgentDetectionRuleUpdateAttributes,
        )
        from datadog_api_client.v2.model.security_agent_detection_rule_type import SecurityAgentDetectionRuleType

        return {
            "attributes": (SecurityAgentDetectionRuleUpdateAttributes,),
            "id": (str,),
            "type": (SecurityAgentDetectionRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentDetectionRuleUpdateAttributes,
        id: str,
        type: SecurityAgentDetectionRuleType,
        **kwargs,
    ):
        """
        The new setting of a detection rule.

        :param attributes: The new setting of a detection rule.
        :type attributes: SecurityAgentDetectionRuleUpdateAttributes

        :param id: The ID of the detection rule. It must match the ID in the path, or the request returns ``422``.
        :type id: str

        :param type: The type of the resource. Always ``security_agent_detection_rule``.
        :type type: SecurityAgentDetectionRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
