"""
Update a pipeline preserves opaque UI metadata
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.observability_pipelines_api import ObservabilityPipelinesApi
from datadog_api_client.v2.model.observability_pipeline import ObservabilityPipeline
from datadog_api_client.v2.model.observability_pipeline_config import ObservabilityPipelineConfig
from datadog_api_client.v2.model.observability_pipeline_config_processor_group import (
    ObservabilityPipelineConfigProcessorGroup,
)
from datadog_api_client.v2.model.observability_pipeline_data import ObservabilityPipelineData
from datadog_api_client.v2.model.observability_pipeline_data_attributes import ObservabilityPipelineDataAttributes
from datadog_api_client.v2.model.observability_pipeline_datadog_agent_source import (
    ObservabilityPipelineDatadogAgentSource,
)
from datadog_api_client.v2.model.observability_pipeline_datadog_agent_source_type import (
    ObservabilityPipelineDatadogAgentSourceType,
)
from datadog_api_client.v2.model.observability_pipeline_datadog_logs_destination import (
    ObservabilityPipelineDatadogLogsDestination,
)
from datadog_api_client.v2.model.observability_pipeline_datadog_logs_destination_type import (
    ObservabilityPipelineDatadogLogsDestinationType,
)
from datadog_api_client.v2.model.observability_pipeline_filter_processor import ObservabilityPipelineFilterProcessor
from datadog_api_client.v2.model.observability_pipeline_filter_processor_type import (
    ObservabilityPipelineFilterProcessorType,
)

# there is a valid "pipeline_with_ui_metadata" in the system
PIPELINE_WITH_UI_METADATA_DATA_ATTRIBUTES_CONFIG_UI_METADATA = environ[
    "PIPELINE_WITH_UI_METADATA_DATA_ATTRIBUTES_CONFIG_UI_METADATA"
]
PIPELINE_WITH_UI_METADATA_DATA_ID = environ["PIPELINE_WITH_UI_METADATA_DATA_ID"]

body = ObservabilityPipeline(
    data=ObservabilityPipelineData(
        id=PIPELINE_WITH_UI_METADATA_DATA_ID,
        type="pipelines",
        attributes=ObservabilityPipelineDataAttributes(
            name="Updated UI metadata Example-Observability-Pipeline",
            config=ObservabilityPipelineConfig(
                sources=[
                    ObservabilityPipelineDatadogAgentSource(
                        id="source-1",
                        type=ObservabilityPipelineDatadogAgentSourceType.DATADOG_AGENT,
                    ),
                ],
                processor_groups=[
                    ObservabilityPipelineConfigProcessorGroup(
                        id="group-1",
                        inputs=[
                            "source-1",
                        ],
                        enabled=True,
                        include="*",
                        processors=[
                            ObservabilityPipelineFilterProcessor(
                                id="filter-1",
                                type=ObservabilityPipelineFilterProcessorType.FILTER,
                                include="*",
                                enabled=True,
                            ),
                        ],
                    ),
                ],
                destinations=[
                    ObservabilityPipelineDatadogLogsDestination(
                        id="destination-1",
                        type=ObservabilityPipelineDatadogLogsDestinationType.DATADOG_LOGS,
                        inputs=[
                            "group-1",
                        ],
                    ),
                ],
                ui_metadata=PIPELINE_WITH_UI_METADATA_DATA_ATTRIBUTES_CONFIG_UI_METADATA,
            ),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ObservabilityPipelinesApi(api_client)
    response = api_instance.update_pipeline(pipeline_id=PIPELINE_WITH_UI_METADATA_DATA_ID, body=body)

    print(response)
