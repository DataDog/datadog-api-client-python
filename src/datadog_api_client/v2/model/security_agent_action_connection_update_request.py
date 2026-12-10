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
    from datadog_api_client.v2.model.security_agent_action_connection_update_data import (
        SecurityAgentActionConnectionUpdateData,
    )


class SecurityAgentActionConnectionUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_action_connection_update_data import (
            SecurityAgentActionConnectionUpdateData,
        )

        return {
            "data": (SecurityAgentActionConnectionUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityAgentActionConnectionUpdateData, **kwargs):
        """
        Request payload for setting an action connection binding.

        :param data: Request data object for setting an action connection binding.
        :type data: SecurityAgentActionConnectionUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
