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
    from datadog_api_client.v2.model.security_agent_integration_connection_data import (
        SecurityAgentIntegrationConnectionData,
    )


class SecurityAgentIntegrationConnectionUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_integration_connection_data import (
            SecurityAgentIntegrationConnectionData,
        )

        return {
            "data": (SecurityAgentIntegrationConnectionData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityAgentIntegrationConnectionData, **kwargs):
        """
        Request to set an integration connection.

        :param data: The connection that Bits Security Analyst uses for an external tool.
        :type data: SecurityAgentIntegrationConnectionData
        """
        super().__init__(kwargs)

        self_.data = data
