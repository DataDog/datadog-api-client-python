"""
Update the Bits Security Analyst settings returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_minimum_severity import SecurityAgentMinimumSeverity
from datadog_api_client.v2.model.security_agent_settings_type import SecurityAgentSettingsType
from datadog_api_client.v2.model.security_agent_settings_update_attributes import SecurityAgentSettingsUpdateAttributes
from datadog_api_client.v2.model.security_agent_settings_update_data import SecurityAgentSettingsUpdateData
from datadog_api_client.v2.model.security_agent_settings_update_request import SecurityAgentSettingsUpdateRequest

body = SecurityAgentSettingsUpdateRequest(
    data=SecurityAgentSettingsUpdateData(
        type=SecurityAgentSettingsType.SETTINGS,
        attributes=SecurityAgentSettingsUpdateAttributes(
            minimum_severity=SecurityAgentMinimumSeverity.MEDIUM,
            query_filter="source:cloudtrail",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_settings(body=body)

    print(response)
