"""
Create an incident Google Chat configuration returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_google_chat_configuration_data_attributes_request import (
    IncidentGoogleChatConfigurationDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_google_chat_configuration_data_request import (
    IncidentGoogleChatConfigurationDataRequest,
)
from datadog_api_client.v2.model.incident_google_chat_configuration_relationships_request import (
    IncidentGoogleChatConfigurationRelationshipsRequest,
)
from datadog_api_client.v2.model.incident_google_chat_configuration_request import (
    IncidentGoogleChatConfigurationRequest,
)
from datadog_api_client.v2.model.incident_google_chat_configuration_type import IncidentGoogleChatConfigurationType
from datadog_api_client.v2.model.incident_type_type import IncidentTypeType
from datadog_api_client.v2.model.relationship_to_incident_type import RelationshipToIncidentType
from datadog_api_client.v2.model.relationship_to_incident_type_data import RelationshipToIncidentTypeData

body = IncidentGoogleChatConfigurationRequest(
    data=IncidentGoogleChatConfigurationDataRequest(
        type=IncidentGoogleChatConfigurationType.GOOGLE_CHAT_CONFIGURATIONS,
        attributes=IncidentGoogleChatConfigurationDataAttributesRequest(
            domain_id="my-domain",
            space_name_template="{{incident.title}}",
            space_time_zone="America/New_York",
            space_target_audience_id="123456789",
        ),
        relationships=IncidentGoogleChatConfigurationRelationshipsRequest(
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
configuration.unstable_operations["create_incident_google_chat_configuration"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.create_incident_google_chat_configuration(body=body)

    print(response)
