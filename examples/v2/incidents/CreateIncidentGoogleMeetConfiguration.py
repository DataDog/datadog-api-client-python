"""
Create an incident Google Meet configuration returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_google_meet_configuration_data_attributes_request import (
    IncidentGoogleMeetConfigurationDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_google_meet_configuration_data_request import (
    IncidentGoogleMeetConfigurationDataRequest,
)
from datadog_api_client.v2.model.incident_google_meet_configuration_relationships_request import (
    IncidentGoogleMeetConfigurationRelationshipsRequest,
)
from datadog_api_client.v2.model.incident_google_meet_configuration_request import (
    IncidentGoogleMeetConfigurationRequest,
)
from datadog_api_client.v2.model.incident_google_meet_configuration_type import IncidentGoogleMeetConfigurationType
from datadog_api_client.v2.model.incident_type_type import IncidentTypeType
from datadog_api_client.v2.model.relationship_to_incident_type import RelationshipToIncidentType
from datadog_api_client.v2.model.relationship_to_incident_type_data import RelationshipToIncidentTypeData

body = IncidentGoogleMeetConfigurationRequest(
    data=IncidentGoogleMeetConfigurationDataRequest(
        type=IncidentGoogleMeetConfigurationType.GOOGLE_MEET_CONFIGURATIONS,
        attributes=IncidentGoogleMeetConfigurationDataAttributesRequest(
            allow_manual_meeting_creation=True,
            auto_summarize=False,
        ),
        relationships=IncidentGoogleMeetConfigurationRelationshipsRequest(
            incident_type=RelationshipToIncidentType(
                data=RelationshipToIncidentTypeData(
                    id="00000000-0000-0000-0000-000000000000",
                    type=IncidentTypeType.INCIDENT_TYPES,
                ),
            ),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_incident_google_meet_configuration"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.create_incident_google_meet_configuration(body=body)

    print(response)
