"""
Update an incident status returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_status_color import IncidentStatusColor
from datadog_api_client.v2.model.incident_status_patch_data_attributes_request import (
    IncidentStatusPatchDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_status_patch_data_request import IncidentStatusPatchDataRequest
from datadog_api_client.v2.model.incident_status_patch_request import IncidentStatusPatchRequest
from datadog_api_client.v2.model.incident_status_type import IncidentStatusType

# there is a valid "incident_status" in the system
INCIDENT_STATUS_DATA_ID = environ["INCIDENT_STATUS_DATA_ID"]

body = IncidentStatusPatchRequest(
    data=IncidentStatusPatchDataRequest(
        id=INCIDENT_STATUS_DATA_ID,
        type=IncidentStatusType.INCIDENT_STATUSES,
        attributes=IncidentStatusPatchDataAttributesRequest(
            description="The team is investigating the cause of the incident.",
            color=IncidentStatusColor.ORANGE,
            ordinal="1.5",
            enabled=True,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_incident_status"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.update_incident_status(status_id=INCIDENT_STATUS_DATA_ID, body=body)

    print(response)
