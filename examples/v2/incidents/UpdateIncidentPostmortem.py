"""
Update incident postmortem returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_postmortem_status import IncidentPostmortemStatus
from datadog_api_client.v2.model.incident_postmortem_type import IncidentPostmortemType
from datadog_api_client.v2.model.incident_postmortem_update_attributes import IncidentPostmortemUpdateAttributes
from datadog_api_client.v2.model.incident_postmortem_update_data import IncidentPostmortemUpdateData
from datadog_api_client.v2.model.incident_postmortem_update_request import IncidentPostmortemUpdateRequest

# there is a valid "incident" in the system
INCIDENT_DATA_ID = environ["INCIDENT_DATA_ID"]

# there is a valid "incident_postmortem" in the system
INCIDENT_POSTMORTEM_DATA_ID = environ["INCIDENT_POSTMORTEM_DATA_ID"]

body = IncidentPostmortemUpdateRequest(
    data=IncidentPostmortemUpdateData(
        id=INCIDENT_POSTMORTEM_DATA_ID,
        type=IncidentPostmortemType.INCIDENT_POSTMORTEMS,
        attributes=IncidentPostmortemUpdateAttributes(
            status=IncidentPostmortemStatus.COMPLETED,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_incident_postmortem"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.update_incident_postmortem(incident_id=INCIDENT_DATA_ID, body=body)

    print(response)
