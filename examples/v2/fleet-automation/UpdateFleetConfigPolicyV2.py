"""
Replace a configuration policy returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.fleet_automation_api import FleetAutomationApi
from datadog_api_client.v2.model.fleet_config_policy_v2_resource_type import FleetConfigPolicyV2ResourceType
from datadog_api_client.v2.model.fleet_config_policy_v2_status import FleetConfigPolicyV2Status
from datadog_api_client.v2.model.fleet_config_policy_v2_update_attributes import FleetConfigPolicyV2UpdateAttributes
from datadog_api_client.v2.model.fleet_config_policy_v2_update_data import FleetConfigPolicyV2UpdateData
from datadog_api_client.v2.model.fleet_config_policy_v2_update_request import FleetConfigPolicyV2UpdateRequest

# there is a valid "fleet_config_policy" in the system
FLEET_CONFIG_POLICY_ID = environ["FLEET_CONFIG_POLICY_ID"]

body = FleetConfigPolicyV2UpdateRequest(
    data=FleetConfigPolicyV2UpdateData(
        attributes=FleetConfigPolicyV2UpdateAttributes(
            config_operations='[{"file_op":"merge-patch","file_path":"/datadog.yaml","patch":{"tags":["env:prod","updated:true"]}}]',
            description="Updated configuration policy",
            name="Updated Example-Fleet-Automation policy",
            query="env:prod AND service:example-fleet-automation",
            status=FleetConfigPolicyV2Status.INACTIVE,
            tags=[
                "team:fleet",
                "updated:true",
            ],
            version=1,
        ),
        id=FLEET_CONFIG_POLICY_ID,
        type=FleetConfigPolicyV2ResourceType.CONFIG_POLICY,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_fleet_config_policy_v2"] = True
with ApiClient(configuration) as api_client:
    api_instance = FleetAutomationApi(api_client)
    response = api_instance.update_fleet_config_policy_v2(id=FLEET_CONFIG_POLICY_ID, body=body)

    print(response)
