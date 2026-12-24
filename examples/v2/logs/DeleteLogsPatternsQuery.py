"""
Cancel a logs patterns query returns "No Content" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.logs_api import LogsApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["delete_logs_patterns_query"] = True
with ApiClient(configuration) as api_client:
    api_instance = LogsApi(api_client)
    api_instance.delete_logs_patterns_query(
        request_id="request_id",
    )
