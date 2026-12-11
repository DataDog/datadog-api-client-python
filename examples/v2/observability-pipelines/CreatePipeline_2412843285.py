"""
Create a pipeline preserves opaque UI metadata
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.observability_pipelines_api import ObservabilityPipelinesApi
from datadog_api_client.v2.model.observability_pipeline_config import ObservabilityPipelineConfig
from datadog_api_client.v2.model.observability_pipeline_config_processor_group import (
    ObservabilityPipelineConfigProcessorGroup,
)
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
from datadog_api_client.v2.model.observability_pipeline_spec import ObservabilityPipelineSpec
from datadog_api_client.v2.model.observability_pipeline_spec_data import ObservabilityPipelineSpecData

body = ObservabilityPipelineSpec(
    data=ObservabilityPipelineSpecData(
        type="pipelines",
        attributes=ObservabilityPipelineDataAttributes(
            name="UI metadata Example-Observability-Pipeline",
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
                ui_metadata="eyJzaGFyZWRQcm9jZXNzb3JHcm91cElkIjoiZ3JvdXAtMSIsInByZXByb2Nlc3Nvckdyb3VwSWRzIjpbXX0=",
            ),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ObservabilityPipelinesApi(api_client)
    response = api_instance.create_pipeline(body=body)

    print(response)
