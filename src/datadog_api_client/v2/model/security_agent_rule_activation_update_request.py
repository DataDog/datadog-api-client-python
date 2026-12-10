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
    from datadog_api_client.v2.model.security_agent_rule_activation_update_data import (
        SecurityAgentRuleActivationUpdateData,
    )


class SecurityAgentRuleActivationUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_rule_activation_update_data import (
            SecurityAgentRuleActivationUpdateData,
        )

        return {
            "data": (SecurityAgentRuleActivationUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityAgentRuleActivationUpdateData, **kwargs):
        """
        Request payload for setting a single detection rule activation.

        :param data: Request data object for setting a single detection rule activation.
        :type data: SecurityAgentRuleActivationUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
