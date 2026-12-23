"""
Update an incident Google Chat configuration returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_google_chat_configuration_patch_data_attributes_request import (
    IncidentGoogleChatConfigurationPatchDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_google_chat_configuration_patch_data_request import (
    IncidentGoogleChatConfigurationPatchDataRequest,
)
from datadog_api_client.v2.model.incident_google_chat_configuration_patch_request import (
    IncidentGoogleChatConfigurationPatchRequest,
)
from datadog_api_client.v2.model.incident_google_chat_configuration_type import IncidentGoogleChatConfigurationType
from uuid import UUID

body = IncidentGoogleChatConfigurationPatchRequest(
    data=IncidentGoogleChatConfigurationPatchDataRequest(
        id=UUID("00000000-0000-0000-0000-000000000000"),
        type=IncidentGoogleChatConfigurationType.GOOGLE_CHAT_CONFIGURATIONS,
        attributes=IncidentGoogleChatConfigurationPatchDataAttributesRequest(
            domain_id="my-domain",
            space_name_template="{{incident.title}}",
            space_time_zone="America/New_York",
            space_target_audience_id="123456789",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_incident_google_chat_configuration"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.update_incident_google_chat_configuration(
        id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"), body=body
    )

    print(response)
