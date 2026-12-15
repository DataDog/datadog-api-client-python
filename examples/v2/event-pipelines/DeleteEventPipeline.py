"""
Delete an event pipeline returns "No Content" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.event_pipelines_api import EventPipelinesApi

# there is a valid "event_pipeline" in the system
EVENT_PIPELINE_DATA_ID = environ["EVENT_PIPELINE_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["delete_event_pipeline"] = True
with ApiClient(configuration) as api_client:
    api_instance = EventPipelinesApi(api_client)
    api_instance.delete_event_pipeline(
        pipeline_id=EVENT_PIPELINE_DATA_ID,
    )
