"""
List Server filtering entries returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_filtering_api import MetricsFilteringApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["list_server_filtering_entries"] = True
with ApiClient(configuration) as api_client:
    api_instance = MetricsFilteringApi(api_client)
    response = api_instance.list_server_filtering_entries()

    print(response)
