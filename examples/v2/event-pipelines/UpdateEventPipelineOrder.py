"""
Update the event pipeline order returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.event_pipelines_api import EventPipelinesApi
from datadog_api_client.v2.model.event_pipeline_order_attributes import EventPipelineOrderAttributes
from datadog_api_client.v2.model.event_pipeline_order_type import EventPipelineOrderType
from datadog_api_client.v2.model.event_pipeline_order_update_data import EventPipelineOrderUpdateData
from datadog_api_client.v2.model.event_pipeline_order_update_request import EventPipelineOrderUpdateRequest

# there is a valid "event_pipeline_order" in the system
EVENT_PIPELINE_ORDER_ATTRIBUTES_PIPELINE_IDS_0 = environ["EVENT_PIPELINE_ORDER_ATTRIBUTES_PIPELINE_IDS_0"]

body = EventPipelineOrderUpdateRequest(
    data=EventPipelineOrderUpdateData(
        type=EventPipelineOrderType.EVENT_PIPELINE_ORDER,
        attributes=EventPipelineOrderAttributes(
            pipeline_ids=[
                EVENT_PIPELINE_ORDER_ATTRIBUTES_PIPELINE_IDS_0,
            ],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_event_pipeline_order"] = True
with ApiClient(configuration) as api_client:
    api_instance = EventPipelinesApi(api_client)
    response = api_instance.update_event_pipeline_order(body=body)

    print(response)
