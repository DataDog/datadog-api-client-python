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
    from datadog_api_client.v2.model.security_agent_action_connection_update_attributes import (
        SecurityAgentActionConnectionUpdateAttributes,
    )
    from datadog_api_client.v2.model.security_agent_action_connection_type import SecurityAgentActionConnectionType


class SecurityAgentActionConnectionUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_action_connection_update_attributes import (
            SecurityAgentActionConnectionUpdateAttributes,
        )
        from datadog_api_client.v2.model.security_agent_action_connection_type import SecurityAgentActionConnectionType

        return {
            "attributes": (SecurityAgentActionConnectionUpdateAttributes,),
            "type": (SecurityAgentActionConnectionType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentActionConnectionUpdateAttributes,
        type: SecurityAgentActionConnectionType,
        **kwargs,
    ):
        """
        Request data object for setting an action connection binding.

        :param attributes: Attributes for setting an external tool action connection binding.
        :type attributes: SecurityAgentActionConnectionUpdateAttributes

        :param type: Resource type for an external tool action connection binding.
        :type type: SecurityAgentActionConnectionType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
