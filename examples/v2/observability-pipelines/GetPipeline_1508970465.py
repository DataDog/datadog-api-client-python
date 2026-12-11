"""
Get a pipeline preserves opaque UI metadata
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.observability_pipelines_api import ObservabilityPipelinesApi

# there is a valid "pipeline_with_ui_metadata" in the system
PIPELINE_WITH_UI_METADATA_DATA_ID = environ["PIPELINE_WITH_UI_METADATA_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ObservabilityPipelinesApi(api_client)
    response = api_instance.get_pipeline(
        pipeline_id=PIPELINE_WITH_UI_METADATA_DATA_ID,
    )

    print(response)
