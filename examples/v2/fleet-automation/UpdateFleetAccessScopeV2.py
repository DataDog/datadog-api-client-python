"""
Update an access scope returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.fleet_automation_api import FleetAutomationApi
from datadog_api_client.v2.model.fleet_access_scope_features import FleetAccessScopeFeatures
from datadog_api_client.v2.model.fleet_access_scope_type import FleetAccessScopeType
from datadog_api_client.v2.model.fleet_access_scope_update_attributes import FleetAccessScopeUpdateAttributes
from datadog_api_client.v2.model.fleet_access_scope_update_data import FleetAccessScopeUpdateData
from datadog_api_client.v2.model.fleet_access_scope_update_request import FleetAccessScopeUpdateRequest

# there is a valid "fleet_access_scope" in the system
FLEET_ACCESS_SCOPE_ID = environ["FLEET_ACCESS_SCOPE_ID"]

body = FleetAccessScopeUpdateRequest(
    data=FleetAccessScopeUpdateData(
        attributes=FleetAccessScopeUpdateAttributes(
            features=FleetAccessScopeFeatures(
                configure=True,
            ),
        ),
        type=FleetAccessScopeType.ACCESS_SCOPE,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_fleet_access_scope_v2"] = True
with ApiClient(configuration) as api_client:
    api_instance = FleetAutomationApi(api_client)
    response = api_instance.update_fleet_access_scope_v2(id=FLEET_ACCESS_SCOPE_ID, body=body)

    print(response)
