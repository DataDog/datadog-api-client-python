"""
Create an incident configuration returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_configuration_data_attributes_request import (
    IncidentConfigurationDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_configuration_data_request import IncidentConfigurationDataRequest
from datadog_api_client.v2.model.incident_configuration_request import IncidentConfigurationRequest
from datadog_api_client.v2.model.incident_configuration_type import IncidentConfigurationType

body = IncidentConfigurationRequest(
    data=IncidentConfigurationDataRequest(
        type=IncidentConfigurationType.INCIDENTS_CONFIGURATIONS,
        attributes=IncidentConfigurationDataAttributesRequest(
            include_in_search=True,
            include_in_analytics=True,
            execute_integrations=True,
            execute_notification_rules=True,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_incident_configuration"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.create_incident_configuration(incident_id="incident_id", body=body)

    print(response)
