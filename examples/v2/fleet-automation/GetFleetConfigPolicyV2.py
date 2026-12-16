"""
Get a configuration policy returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.fleet_automation_api import FleetAutomationApi

# there is a valid "fleet_config_policy" in the system
FLEET_CONFIG_POLICY_ID = environ["FLEET_CONFIG_POLICY_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_fleet_config_policy_v2"] = True
with ApiClient(configuration) as api_client:
    api_instance = FleetAutomationApi(api_client)
    response = api_instance.get_fleet_config_policy_v2(
        id=FLEET_CONFIG_POLICY_ID,
    )

    print(response)
