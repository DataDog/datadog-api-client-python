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
    from datadog_api_client.v2.model.security_agent_integration_connection_data import (
        SecurityAgentIntegrationConnectionData,
    )


class SecurityAgentIntegrationConnectionListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_integration_connection_data import (
            SecurityAgentIntegrationConnectionData,
        )

        return {
            "data": ([SecurityAgentIntegrationConnectionData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[SecurityAgentIntegrationConnectionData], **kwargs):
        """
        Response containing the integration connections.

        :param data: The tools that have a connection, sorted by tool.
        :type data: [SecurityAgentIntegrationConnectionData]
        """
        super().__init__(kwargs)

        self_.data = data
