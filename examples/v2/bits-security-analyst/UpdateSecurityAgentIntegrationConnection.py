"""
Set an integration connection returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_integration_connection_attributes import (
    SecurityAgentIntegrationConnectionAttributes,
)
from datadog_api_client.v2.model.security_agent_integration_connection_data import (
    SecurityAgentIntegrationConnectionData,
)
from datadog_api_client.v2.model.security_agent_integration_connection_type import (
    SecurityAgentIntegrationConnectionType,
)
from datadog_api_client.v2.model.security_agent_integration_connection_update_request import (
    SecurityAgentIntegrationConnectionUpdateRequest,
)

# there is a valid "action_connection" in the system
ACTION_CONNECTION_DATA_ID = environ["ACTION_CONNECTION_DATA_ID"]

body = SecurityAgentIntegrationConnectionUpdateRequest(
    data=SecurityAgentIntegrationConnectionData(
        id="aws",
        type=SecurityAgentIntegrationConnectionType.INTEGRATION_CONNECTIONS,
        attributes=SecurityAgentIntegrationConnectionAttributes(
            connection_id=ACTION_CONNECTION_DATA_ID,
        ),
    ),
)

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_integration_connection(source="aws", body=body)

    print(response)
