"""
Create a configuration policy returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.fleet_automation_api import FleetAutomationApi
from datadog_api_client.v2.model.fleet_config_policy_v2_create_attributes import FleetConfigPolicyV2CreateAttributes
from datadog_api_client.v2.model.fleet_config_policy_v2_create_data import FleetConfigPolicyV2CreateData
from datadog_api_client.v2.model.fleet_config_policy_v2_create_request import FleetConfigPolicyV2CreateRequest
from datadog_api_client.v2.model.fleet_config_policy_v2_resource_type import FleetConfigPolicyV2ResourceType
from datadog_api_client.v2.model.fleet_config_policy_v2_status import FleetConfigPolicyV2Status

body = FleetConfigPolicyV2CreateRequest(
    data=FleetConfigPolicyV2CreateData(
        attributes=FleetConfigPolicyV2CreateAttributes(
            config_operations='[{"file_op":"merge-patch","file_path":"/datadog.yaml","patch":{"tags":["env:prod"]}}]',
            description="Configuration policy created by BDD test",
            name="Test Example-Fleet-Automation policy",
            query="env:prod AND service:example-fleet-automation",
            status=FleetConfigPolicyV2Status.INACTIVE,
            tags=[
                "team:fleet",
            ],
        ),
        type=FleetConfigPolicyV2ResourceType.CONFIG_POLICY,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_fleet_config_policy_v2"] = True
with ApiClient(configuration) as api_client:
    api_instance = FleetAutomationApi(api_client)
    response = api_instance.create_fleet_config_policy_v2(body=body)

    print(response)
