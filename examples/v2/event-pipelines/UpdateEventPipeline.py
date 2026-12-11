"""
Update an event pipeline returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.event_pipelines_api import EventPipelinesApi
from datadog_api_client.v2.model.event_pipeline_filter import EventPipelineFilter
from datadog_api_client.v2.model.event_pipeline_status_remapper import EventPipelineStatusRemapper
from datadog_api_client.v2.model.event_pipeline_status_remapper_type import EventPipelineStatusRemapperType
from datadog_api_client.v2.model.event_pipeline_type import EventPipelineType
from datadog_api_client.v2.model.event_pipeline_update_attributes import EventPipelineUpdateAttributes
from datadog_api_client.v2.model.event_pipeline_update_data import EventPipelineUpdateData
from datadog_api_client.v2.model.event_pipeline_update_request import EventPipelineUpdateRequest

# there is a valid "event_pipeline" in the system
EVENT_PIPELINE_DATA_ID = environ["EVENT_PIPELINE_DATA_ID"]

body = EventPipelineUpdateRequest(
    data=EventPipelineUpdateData(
        id=EVENT_PIPELINE_DATA_ID,
        type=EventPipelineType.EVENT_PIPELINE,
        attributes=EventPipelineUpdateAttributes(
            name="Example-Event-Pipeline-updated",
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
configuration.unstable_operations["update_event_pipeline"] = True
with ApiClient(configuration) as api_client:
    api_instance = EventPipelinesApi(api_client)
    response = api_instance.update_event_pipeline(pipeline_id=EVENT_PIPELINE_DATA_ID, body=body)

    print(response)
