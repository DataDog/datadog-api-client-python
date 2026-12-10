"""
Set an action connection binding returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_action_connection_type import SecurityAgentActionConnectionType
from datadog_api_client.v2.model.security_agent_action_connection_update_attributes import (
    SecurityAgentActionConnectionUpdateAttributes,
)
from datadog_api_client.v2.model.security_agent_action_connection_update_data import (
    SecurityAgentActionConnectionUpdateData,
)
from datadog_api_client.v2.model.security_agent_action_connection_update_request import (
    SecurityAgentActionConnectionUpdateRequest,
)
from uuid import UUID

body = SecurityAgentActionConnectionUpdateRequest(
    data=SecurityAgentActionConnectionUpdateData(
        attributes=SecurityAgentActionConnectionUpdateAttributes(
            connection_id=UUID("3f2504e0-4f89-11d3-9a0c-0305e82c3301"),
        ),
        type=SecurityAgentActionConnectionType.ACTION_CONNECTION_BINDING,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_security_agent_action_connection"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_action_connection(source_id="urlscan", body=body)

    print(response)
