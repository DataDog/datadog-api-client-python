"""
Create an incident status returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_status_category import IncidentStatusCategory
from datadog_api_client.v2.model.incident_status_color import IncidentStatusColor
from datadog_api_client.v2.model.incident_status_data_attributes_request import IncidentStatusDataAttributesRequest
from datadog_api_client.v2.model.incident_status_data_request import IncidentStatusDataRequest
from datadog_api_client.v2.model.incident_status_incident_type_relationship import (
    IncidentStatusIncidentTypeRelationship,
)
from datadog_api_client.v2.model.incident_status_incident_type_relationship_data import (
    IncidentStatusIncidentTypeRelationshipData,
)
from datadog_api_client.v2.model.incident_status_relationships_request import IncidentStatusRelationshipsRequest
from datadog_api_client.v2.model.incident_status_request import IncidentStatusRequest
from datadog_api_client.v2.model.incident_status_type import IncidentStatusType
from datadog_api_client.v2.model.incident_type_type import IncidentTypeType

# there is a valid "incident_type" in the system
INCIDENT_TYPE_DATA_ID = environ["INCIDENT_TYPE_DATA_ID"]

body = IncidentStatusRequest(
    data=IncidentStatusDataRequest(
        type=IncidentStatusType.INCIDENT_STATUSES,
        attributes=IncidentStatusDataAttributesRequest(
            name="Example-Incident",
            description="The team is investigating the cause of the incident.",
            color=IncidentStatusColor.RED,
            category=IncidentStatusCategory.LIVE,
            is_default=False,
            enabled=True,
        ),
        relationships=IncidentStatusRelationshipsRequest(
            incident_type=IncidentStatusIncidentTypeRelationship(
                data=IncidentStatusIncidentTypeRelationshipData(
                    id=INCIDENT_TYPE_DATA_ID,
                    type=IncidentTypeType.INCIDENT_TYPES,
                ),
            ),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_incident_status"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.create_incident_status(body=body)

    print(response)
