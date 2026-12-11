"""
Get the event pipeline order returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.event_pipelines_api import EventPipelinesApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_event_pipeline_order"] = True
with ApiClient(configuration) as api_client:
    api_instance = EventPipelinesApi(api_client)
    response = api_instance.get_event_pipeline_order()

    print(response)
