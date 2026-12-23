"""
Create an on-call page from an incident returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_create_on_call_page_data_attributes_request import (
    IncidentCreateOnCallPageDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_create_on_call_page_data_request import IncidentCreateOnCallPageDataRequest
from datadog_api_client.v2.model.incident_create_on_call_page_request import IncidentCreateOnCallPageRequest
from datadog_api_client.v2.model.incident_create_page_from_incident_type import IncidentCreatePageFromIncidentType
from datadog_api_client.v2.model.incident_page_role_reference import IncidentPageRoleReference
from datadog_api_client.v2.model.incident_page_role_type import IncidentPageRoleType
from datadog_api_client.v2.model.incident_page_target import IncidentPageTarget
from datadog_api_client.v2.model.incident_page_target_type import IncidentPageTargetType
from uuid import UUID

body = IncidentCreateOnCallPageRequest(
    data=IncidentCreateOnCallPageDataRequest(
        type=IncidentCreatePageFromIncidentType.PAGE,
        attributes=IncidentCreateOnCallPageDataAttributesRequest(
            title="Production outage - SEV-1",
            description="A critical incident affecting production systems.",
            services=[
                "web-store",
            ],
            tags=[
                "env:prod",
            ],
            target=IncidentPageTarget(
                type=IncidentPageTargetType.TEAM_UUID,
                identifier="my-team-handle",
            ),
            role=IncidentPageRoleReference(
                type=IncidentPageRoleType.INCIDENT_USER_DEFINED_ROLES,
                id=UUID("00000000-0000-0000-0000-000000000000"),
            ),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_on_call_page_from_incident"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.create_on_call_page_from_incident(incident_id="incident_id", body=body)

    print(response)
