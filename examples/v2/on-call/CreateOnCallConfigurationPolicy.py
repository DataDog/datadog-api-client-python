"""
Create an On-Call configuration policy returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.on_call_api import OnCallApi
from datadog_api_client.v2.model.configuration_policy_channel import ConfigurationPolicyChannel
from datadog_api_client.v2.model.configuration_policy_create_request import ConfigurationPolicyCreateRequest
from datadog_api_client.v2.model.configuration_policy_create_request_data import ConfigurationPolicyCreateRequestData
from datadog_api_client.v2.model.configuration_policy_policy_type import ConfigurationPolicyPolicyType
from datadog_api_client.v2.model.configuration_policy_request_attributes import ConfigurationPolicyRequestAttributes
from datadog_api_client.v2.model.configuration_policy_request_relationships import (
    ConfigurationPolicyRequestRelationships,
)
from datadog_api_client.v2.model.configuration_policy_scope import ConfigurationPolicyScope
from datadog_api_client.v2.model.configuration_policy_type import ConfigurationPolicyType
from datadog_api_client.v2.model.configuration_policy_urgency import ConfigurationPolicyUrgency
from datadog_api_client.v2.model.data_relationships_teams import DataRelationshipsTeams
from datadog_api_client.v2.model.data_relationships_teams_data_items import DataRelationshipsTeamsDataItems
from datadog_api_client.v2.model.data_relationships_teams_data_items_type import DataRelationshipsTeamsDataItemsType

body = ConfigurationPolicyCreateRequest(
    data=ConfigurationPolicyCreateRequestData(
        attributes=ConfigurationPolicyRequestAttributes(
            enabled=True,
            enforced=True,
            policy_type=ConfigurationPolicyPolicyType.NOTIFICATION_PROFILE,
            scope=ConfigurationPolicyScope(
                channel=ConfigurationPolicyChannel.PUSH,
                max_delay_minutes=5,
                urgency=ConfigurationPolicyUrgency.HIGH,
            ),
        ),
        relationships=ConfigurationPolicyRequestRelationships(
            teams=DataRelationshipsTeams(
                data=[
                    DataRelationshipsTeamsDataItems(
                        id="00000000-da3a-0000-0000-000000000000",
                        type=DataRelationshipsTeamsDataItemsType.TEAMS,
                    ),
                ],
            ),
        ),
        type=ConfigurationPolicyType.CONFIGURATION_POLICIES,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_on_call_configuration_policy"] = True
with ApiClient(configuration) as api_client:
    api_instance = OnCallApi(api_client)
    response = api_instance.create_on_call_configuration_policy(body=body)

    print(response)
