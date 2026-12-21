"""
Validate an observability pipeline with database source mssql engine returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.observability_pipelines_api import ObservabilityPipelinesApi
from datadog_api_client.v2.model.observability_pipeline_azure_data_explorer_destination_auth_managed_identity import (
    ObservabilityPipelineAzureDataExplorerDestinationAuthManagedIdentity,
)
from datadog_api_client.v2.model.observability_pipeline_azure_data_explorer_destination_auth_managed_identity_kind import (
    ObservabilityPipelineAzureDataExplorerDestinationAuthManagedIdentityKind,
)
from datadog_api_client.v2.model.observability_pipeline_config import ObservabilityPipelineConfig
from datadog_api_client.v2.model.observability_pipeline_config_processor_group import (
    ObservabilityPipelineConfigProcessorGroup,
)
from datadog_api_client.v2.model.observability_pipeline_data_attributes import ObservabilityPipelineDataAttributes
from datadog_api_client.v2.model.observability_pipeline_database_source import ObservabilityPipelineDatabaseSource
from datadog_api_client.v2.model.observability_pipeline_database_source_engine import (
    ObservabilityPipelineDatabaseSourceEngine,
)
from datadog_api_client.v2.model.observability_pipeline_database_source_engine_auth import (
    ObservabilityPipelineDatabaseSourceEngineAuth,
)
from datadog_api_client.v2.model.observability_pipeline_database_source_engine_auth_strategy import (
    ObservabilityPipelineDatabaseSourceEngineAuthStrategy,
)
from datadog_api_client.v2.model.observability_pipeline_database_source_engine_type import (
    ObservabilityPipelineDatabaseSourceEngineType,
)
from datadog_api_client.v2.model.observability_pipeline_database_source_query import (
    ObservabilityPipelineDatabaseSourceQuery,
)
from datadog_api_client.v2.model.observability_pipeline_database_source_query_execution import (
    ObservabilityPipelineDatabaseSourceQueryExecution,
)
from datadog_api_client.v2.model.observability_pipeline_database_source_query_execution_mode import (
    ObservabilityPipelineDatabaseSourceQueryExecutionMode,
)
from datadog_api_client.v2.model.observability_pipeline_database_source_type import (
    ObservabilityPipelineDatabaseSourceType,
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
        attributes=ObservabilityPipelineDataAttributes(
            config=ObservabilityPipelineConfig(
                destinations=[
                    ObservabilityPipelineDatadogLogsDestination(
                        id="datadog-logs-destination",
                        inputs=[
                            "my-processor-group",
                        ],
                        type=ObservabilityPipelineDatadogLogsDestinationType.DATADOG_LOGS,
                    ),
                ],
                processor_groups=[
                    ObservabilityPipelineConfigProcessorGroup(
                        enabled=True,
                        id="my-processor-group",
                        include="service:my-service",
                        inputs=[
                            "database-source",
                        ],
                        processors=[
                            ObservabilityPipelineFilterProcessor(
                                enabled=True,
                                id="filter-processor",
                                include="service:my-service",
                                type=ObservabilityPipelineFilterProcessorType.FILTER,
                            ),
                        ],
                    ),
                ],
                sources=[
                    ObservabilityPipelineDatabaseSource(
                        id="database-source",
                        type=ObservabilityPipelineDatabaseSourceType.DATABASE,
                        engine=ObservabilityPipelineDatabaseSourceEngine(
                            type=ObservabilityPipelineDatabaseSourceEngineType.MSSQL,
                            connection_string_key="SOURCE_DATABASE_CONNECTION_STRING",
                            auth=ObservabilityPipelineDatabaseSourceEngineAuth(
                                strategy=ObservabilityPipelineDatabaseSourceEngineAuthStrategy.ENTRA_ID,
                                credential=ObservabilityPipelineAzureDataExplorerDestinationAuthManagedIdentity(
                                    azure_credential_kind=ObservabilityPipelineAzureDataExplorerDestinationAuthManagedIdentityKind.MANAGED_IDENTITY,
                                ),
                            ),
                        ),
                        queries=[
                            ObservabilityPipelineDatabaseSourceQuery(
                                name="recent-orders",
                                file_path="queries/recent_orders.sql",
                                execution=ObservabilityPipelineDatabaseSourceQueryExecution(
                                    mode=ObservabilityPipelineDatabaseSourceQueryExecutionMode.BATCH,
                                ),
                                schedule="0 2 * * *",
                            ),
                        ],
                    ),
                ],
            ),
            name="Pipeline with Database Source MSSQL",
        ),
        type="pipelines",
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ObservabilityPipelinesApi(api_client)
    response = api_instance.validate_pipeline(body=body)

    print(response)
