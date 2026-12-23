"""
Link a page to an incident returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_on_call_page_data_attributes_request import (
    IncidentOnCallPageDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_on_call_page_data_request import IncidentOnCallPageDataRequest
from datadog_api_client.v2.model.incident_on_call_page_link_request import IncidentOnCallPageLinkRequest
from datadog_api_client.v2.model.incident_on_call_page_target import IncidentOnCallPageTarget
from datadog_api_client.v2.model.incident_on_call_page_type import IncidentOnCallPageType

body = IncidentOnCallPageLinkRequest(
    data=IncidentOnCallPageDataRequest(
        id="PAGE-12345",
        type=IncidentOnCallPageType.PAGE,
        attributes=IncidentOnCallPageDataAttributesRequest(
            key="PAGE-12345",
            team_id="team-abc-123",
            page_target=IncidentOnCallPageTarget(
                type="team_handle",
                identifier="my-oncall-team",
            ),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["link_page_to_incident"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.link_page_to_incident(incident_id="incident_id", body=body)

    print(response)
