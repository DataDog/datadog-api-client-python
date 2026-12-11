"""
Create an event pipeline returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.event_pipelines_api import EventPipelinesApi
from datadog_api_client.v2.model.event_pipeline_create_attributes import EventPipelineCreateAttributes
from datadog_api_client.v2.model.event_pipeline_create_data import EventPipelineCreateData
from datadog_api_client.v2.model.event_pipeline_create_request import EventPipelineCreateRequest
from datadog_api_client.v2.model.event_pipeline_filter import EventPipelineFilter
from datadog_api_client.v2.model.event_pipeline_status_remapper import EventPipelineStatusRemapper
from datadog_api_client.v2.model.event_pipeline_status_remapper_type import EventPipelineStatusRemapperType
from datadog_api_client.v2.model.event_pipeline_type import EventPipelineType

body = EventPipelineCreateRequest(
    data=EventPipelineCreateData(
        type=EventPipelineType.EVENT_PIPELINE,
        attributes=EventPipelineCreateAttributes(
            name="Example-Event-Pipeline",
            is_enabled=False,
            filter=EventPipelineFilter(
                query="source:datadog-api-client-test",
            ),
            processors=[
                EventPipelineStatusRemapper(
                    type=EventPipelineStatusRemapperType.STATUS_REMAPPER,
                    name="Remap status",
                    is_enabled=True,
                    sources=[
                        "state",
                    ],
                ),
            ],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_event_pipeline"] = True
with ApiClient(configuration) as api_client:
    api_instance = EventPipelinesApi(api_client)
    response = api_instance.create_event_pipeline(body=body)

    print(response)
