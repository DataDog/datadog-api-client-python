"""
Get a logs patterns query returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.logs_api import LogsApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_logs_patterns_query"] = True
with ApiClient(configuration) as api_client:
    api_instance = LogsApi(api_client)
    response = api_instance.get_logs_patterns_query(
        request_id="request_id",
    )

    print(response)
