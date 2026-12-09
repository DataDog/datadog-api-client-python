"""
Update Bits Security Analyst settings returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_grouping_action import SecurityAgentGroupingAction
from datadog_api_client.v2.model.security_agent_grouping_on_match import SecurityAgentGroupingOnMatch
from datadog_api_client.v2.model.security_agent_grouping_settings import SecurityAgentGroupingSettings
from datadog_api_client.v2.model.security_agent_grouping_settings_version import SecurityAgentGroupingSettingsVersion
from datadog_api_client.v2.model.security_agent_grouping_strategy import SecurityAgentGroupingStrategy
from datadog_api_client.v2.model.security_agent_settings_type import SecurityAgentSettingsType
from datadog_api_client.v2.model.security_agent_settings_update_attributes import SecurityAgentSettingsUpdateAttributes
from datadog_api_client.v2.model.security_agent_settings_update_data import SecurityAgentSettingsUpdateData
from datadog_api_client.v2.model.security_agent_settings_update_request import SecurityAgentSettingsUpdateRequest

body = SecurityAgentSettingsUpdateRequest(
    data=SecurityAgentSettingsUpdateData(
        attributes=SecurityAgentSettingsUpdateAttributes(
            activated=True,
            benign_noise_threshold=30,
            filter_query="env:prod",
            grouping_settings=SecurityAgentGroupingSettings(
                strategies=[
                    SecurityAgentGroupingStrategy(
                        on_match=SecurityAgentGroupingOnMatch(
                            action=SecurityAgentGroupingAction.DEDUPE,
                        ),
                        strategy_id="strat-abc-123",
                    ),
                ],
                version=SecurityAgentGroupingSettingsVersion.ONE,
            ),
            is_standalone=False,
            min_filtered_pct=5,
            min_severity=2,
        ),
        type=SecurityAgentSettingsType.SECURITY_AGENT_SETTINGS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_security_agent_settings"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_settings(body=body)

    print(response)
