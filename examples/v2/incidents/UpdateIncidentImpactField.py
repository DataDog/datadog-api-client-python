"""
Update an incident impact field returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_impact_field_choice import IncidentImpactFieldChoice
from datadog_api_client.v2.model.incident_impact_field_data_attributes_request import (
    IncidentImpactFieldDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_impact_field_data_request import IncidentImpactFieldDataRequest
from datadog_api_client.v2.model.incident_impact_field_relationships_request import (
    IncidentImpactFieldRelationshipsRequest,
)
from datadog_api_client.v2.model.incident_impact_field_request import IncidentImpactFieldRequest
from datadog_api_client.v2.model.incident_impact_field_type import IncidentImpactFieldType
from datadog_api_client.v2.model.incident_impact_field_value_type import IncidentImpactFieldValueType
from datadog_api_client.v2.model.incident_type_type import IncidentTypeType
from datadog_api_client.v2.model.relationship_to_incident_type import RelationshipToIncidentType
from datadog_api_client.v2.model.relationship_to_incident_type_data import RelationshipToIncidentTypeData
from uuid import UUID

body = IncidentImpactFieldRequest(
    data=IncidentImpactFieldDataRequest(
        type=IncidentImpactFieldType.IMPACT_FIELDS,
        attributes=IncidentImpactFieldDataAttributesRequest(
            name="customer_impact_scope",
            display_name="Customer Impact Scope",
            field_type=IncidentImpactFieldValueType.DROPDOWN,
            tag_key="env",
            field_choices=[
                IncidentImpactFieldChoice(
                    value="critical",
                    display_name="Critical",
                    description="Affects all customers",
                ),
            ],
        ),
        relationships=IncidentImpactFieldRelationshipsRequest(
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
configuration.unstable_operations["update_incident_impact_field"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.update_incident_impact_field(
        field_id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"), body=body
    )

    print(response)
