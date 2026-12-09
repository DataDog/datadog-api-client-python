"""
Get the Error Tracking ingestion summary returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.error_tracking_api import ErrorTrackingApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_error_tracking_ingestion_summary"] = True
with ApiClient(configuration) as api_client:
    api_instance = ErrorTrackingApi(api_client)
    response = api_instance.get_error_tracking_ingestion_summary(
        filter_from=1636625471000,
        filter_to=1636629071000,
    )

    print(response)
