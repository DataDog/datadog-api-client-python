"""
Run a data observability monitor returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.data_observability_api import DataObservabilityApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["run_data_observability_monitor"] = True
with ApiClient(configuration) as api_client:
    api_instance = DataObservabilityApi(api_client)
    response = api_instance.run_data_observability_monitor(
        monitor_id=9223372036854775807,
    )

    print(response)
