"""
Create an incident transition form returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_transition_form_data_attributes_request import (
    IncidentTransitionFormDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_transition_form_data_request import IncidentTransitionFormDataRequest
from datadog_api_client.v2.model.incident_transition_form_element import IncidentTransitionFormElement
from datadog_api_client.v2.model.incident_transition_form_element_type import IncidentTransitionFormElementType
from datadog_api_client.v2.model.incident_transition_form_incident_type_relationship import (
    IncidentTransitionFormIncidentTypeRelationship,
)
from datadog_api_client.v2.model.incident_transition_form_incident_type_relationship_data import (
    IncidentTransitionFormIncidentTypeRelationshipData,
)
from datadog_api_client.v2.model.incident_transition_form_relationships_request import (
    IncidentTransitionFormRelationshipsRequest,
)
from datadog_api_client.v2.model.incident_transition_form_request import IncidentTransitionFormRequest
from datadog_api_client.v2.model.incident_transition_form_type import IncidentTransitionFormType
from datadog_api_client.v2.model.incident_type_type import IncidentTypeType
from uuid import UUID

body = IncidentTransitionFormRequest(
    data=IncidentTransitionFormDataRequest(
        type=IncidentTransitionFormType.TRANSITION_FORMS,
        attributes=IncidentTransitionFormDataAttributesRequest(
            incident_state="resolved",
            elements=[
                IncidentTransitionFormElement(
                    element_type=IncidentTransitionFormElementType.USER_DEFINED_FIELD,
                    object_id="00000000-0000-0000-0000-000000000003",
                    required=True,
                ),
            ],
        ),
        relationships=IncidentTransitionFormRelationshipsRequest(
            incident_type=IncidentTransitionFormIncidentTypeRelationship(
                data=IncidentTransitionFormIncidentTypeRelationshipData(
                    id=UUID("00000000-0000-0000-0000-000000000001"),
                    type=IncidentTypeType.INCIDENT_TYPES,
                ),
            ),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_incident_transition_form"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.create_incident_transition_form(body=body)

    print(response)
