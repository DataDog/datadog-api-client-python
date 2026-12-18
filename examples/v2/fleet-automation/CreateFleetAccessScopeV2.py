"""
Create an access scope returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.fleet_automation_api import FleetAutomationApi
from datadog_api_client.v2.model.fleet_access_scope_create_attributes import FleetAccessScopeCreateAttributes
from datadog_api_client.v2.model.fleet_access_scope_create_data import FleetAccessScopeCreateData
from datadog_api_client.v2.model.fleet_access_scope_create_request import FleetAccessScopeCreateRequest
from datadog_api_client.v2.model.fleet_access_scope_features import FleetAccessScopeFeatures
from datadog_api_client.v2.model.fleet_access_scope_type import FleetAccessScopeType

body = FleetAccessScopeCreateRequest(
    data=FleetAccessScopeCreateData(
        attributes=FleetAccessScopeCreateAttributes(
            description="Test Example-Fleet-Automation scope",
            features=FleetAccessScopeFeatures(
                configure=False,
                upgrade=True,
            ),
            query="env:prod AND service:example-fleet-automation",
        ),
        type=FleetAccessScopeType.ACCESS_SCOPE,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_fleet_access_scope_v2"] = True
with ApiClient(configuration) as api_client:
    api_instance = FleetAutomationApi(api_client)
    response = api_instance.create_fleet_access_scope_v2(body=body)

    print(response)
