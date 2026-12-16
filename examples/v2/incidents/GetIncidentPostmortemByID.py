"""
Get incident postmortem by ID returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi

# there is a valid "incident_postmortem" in the system
INCIDENT_POSTMORTEM_DATA_ID = environ["INCIDENT_POSTMORTEM_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_incident_postmortem_by_id"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.get_incident_postmortem_by_id(
        postmortem_id=INCIDENT_POSTMORTEM_DATA_ID,
    )

    print(response)
