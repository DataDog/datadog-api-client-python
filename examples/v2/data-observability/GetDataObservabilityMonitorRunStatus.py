"""
Get data observability monitor run status returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.data_observability_api import DataObservabilityApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_data_observability_monitor_run_status"] = True
with ApiClient(configuration) as api_client:
    api_instance = DataObservabilityApi(api_client)
    response = api_instance.get_data_observability_monitor_run_status(
        run_id="run_id",
    )

    print(response)
