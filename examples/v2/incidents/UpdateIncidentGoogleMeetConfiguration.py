"""
Update an incident Google Meet configuration returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_google_meet_configuration_patch_data_attributes_request import (
    IncidentGoogleMeetConfigurationPatchDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_google_meet_configuration_patch_data_request import (
    IncidentGoogleMeetConfigurationPatchDataRequest,
)
from datadog_api_client.v2.model.incident_google_meet_configuration_patch_request import (
    IncidentGoogleMeetConfigurationPatchRequest,
)
from datadog_api_client.v2.model.incident_google_meet_configuration_type import IncidentGoogleMeetConfigurationType
from uuid import UUID

body = IncidentGoogleMeetConfigurationPatchRequest(
    data=IncidentGoogleMeetConfigurationPatchDataRequest(
        id=UUID("00000000-0000-0000-0000-000000000000"),
        type=IncidentGoogleMeetConfigurationType.GOOGLE_MEET_CONFIGURATIONS,
        attributes=IncidentGoogleMeetConfigurationPatchDataAttributesRequest(
            allow_manual_meeting_creation=True,
            auto_summarize=False,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_incident_google_meet_configuration"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.update_incident_google_meet_configuration(
        id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"), body=body
    )

    print(response)
