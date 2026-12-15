"""
Get incident postmortem returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_postmortem_related_object import IncidentPostmortemRelatedObject

# there is a valid "incident" in the system
INCIDENT_DATA_ID = environ["INCIDENT_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_incident_postmortem"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.get_incident_postmortem(
        incident_id=INCIDENT_DATA_ID,
        include=[
            IncidentPostmortemRelatedObject.INCIDENT,
            IncidentPostmortemRelatedObject.LAST_MODIFIED_BY_USER,
        ],
    )

    print(response)
