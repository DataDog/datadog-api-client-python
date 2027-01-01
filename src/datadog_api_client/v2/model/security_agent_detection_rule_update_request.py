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
    from datadog_api_client.v2.model.security_agent_detection_rule_update_data import (
        SecurityAgentDetectionRuleUpdateData,
    )


class SecurityAgentDetectionRuleUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_detection_rule_update_data import (
            SecurityAgentDetectionRuleUpdateData,
        )

        return {
            "data": (SecurityAgentDetectionRuleUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityAgentDetectionRuleUpdateData, **kwargs):
        """
        Request to turn Bits Security Analyst on or off for a detection rule.

        :param data: The new setting of a detection rule.
        :type data: SecurityAgentDetectionRuleUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
