"""
Update an incident configuration returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_configuration_patch_data_attributes_request import (
    IncidentConfigurationPatchDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_configuration_patch_data_request import IncidentConfigurationPatchDataRequest
from datadog_api_client.v2.model.incident_configuration_patch_request import IncidentConfigurationPatchRequest
from datadog_api_client.v2.model.incident_configuration_type import IncidentConfigurationType
from uuid import UUID

body = IncidentConfigurationPatchRequest(
    data=IncidentConfigurationPatchDataRequest(
        id=UUID("00000000-0000-0000-0000-000000000000"),
        type=IncidentConfigurationType.INCIDENTS_CONFIGURATIONS,
        attributes=IncidentConfigurationPatchDataAttributesRequest(
            include_in_search=True,
            include_in_analytics=True,
            execute_integrations=True,
            execute_notification_rules=True,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_incident_configuration"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.update_incident_configuration(incident_id="incident_id", body=body)

    print(response)
