"""
Delete an incident status returns "No Content" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi

# there is a valid "incident_status" in the system
INCIDENT_STATUS_DATA_ID = environ["INCIDENT_STATUS_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["delete_incident_status"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    api_instance.delete_incident_status(
        status_id=INCIDENT_STATUS_DATA_ID,
    )
