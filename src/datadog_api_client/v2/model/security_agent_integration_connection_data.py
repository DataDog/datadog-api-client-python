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
    from datadog_api_client.v2.model.security_agent_integration_connection_attributes import (
        SecurityAgentIntegrationConnectionAttributes,
    )
    from datadog_api_client.v2.model.security_agent_integration_connection_type import (
        SecurityAgentIntegrationConnectionType,
    )


class SecurityAgentIntegrationConnectionData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_integration_connection_attributes import (
            SecurityAgentIntegrationConnectionAttributes,
        )
        from datadog_api_client.v2.model.security_agent_integration_connection_type import (
            SecurityAgentIntegrationConnectionType,
        )

        return {
            "attributes": (SecurityAgentIntegrationConnectionAttributes,),
            "id": (str,),
            "type": (SecurityAgentIntegrationConnectionType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentIntegrationConnectionAttributes,
        id: str,
        type: SecurityAgentIntegrationConnectionType,
        **kwargs,
    ):
        """
        The connection that Bits Security Analyst uses for an external tool.

        :param attributes: Attributes of an integration connection.
        :type attributes: SecurityAgentIntegrationConnectionAttributes

        :param id: The external tool. In a request, it must match the tool in the path.
        :type id: str

        :param type: Type of the integration connection resource.
        :type type: SecurityAgentIntegrationConnectionType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
