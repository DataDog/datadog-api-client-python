"""
Validate an observability pipeline with Splunk TCP source client_identity allowlist file returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.observability_pipelines_api import ObservabilityPipelinesApi
from datadog_api_client.v2.model.observability_pipeline_client_identity_mode import (
    ObservabilityPipelineClientIdentityMode,
)
from datadog_api_client.v2.model.observability_pipeline_client_identity_with_allowlist_file import (
    ObservabilityPipelineClientIdentityWithAllowlistFile,
)
from datadog_api_client.v2.model.observability_pipeline_config import ObservabilityPipelineConfig
from datadog_api_client.v2.model.observability_pipeline_config_processor_group import (
    ObservabilityPipelineConfigProcessorGroup,
)
from datadog_api_client.v2.model.observability_pipeline_data_attributes import ObservabilityPipelineDataAttributes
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
from datadog_api_client.v2.model.observability_pipeline_mtls_server_tls_with_client_identity import (
    ObservabilityPipelineMtlsServerTlsWithClientIdentity,
)
from datadog_api_client.v2.model.observability_pipeline_spec import ObservabilityPipelineSpec
from datadog_api_client.v2.model.observability_pipeline_spec_data import ObservabilityPipelineSpecData
from datadog_api_client.v2.model.observability_pipeline_splunk_tcp_source import ObservabilityPipelineSplunkTcpSource
from datadog_api_client.v2.model.observability_pipeline_splunk_tcp_source_type import (
    ObservabilityPipelineSplunkTcpSourceType,
)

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
                            "splunk-tcp-source",
                        ],
                        processors=[
                            ObservabilityPipelineFilterProcessor(
                                enabled=True,
                                id="filter-processor",
                                include="status:error",
                                type=ObservabilityPipelineFilterProcessorType.FILTER,
                            ),
                        ],
                    ),
                ],
                sources=[
                    ObservabilityPipelineSplunkTcpSource(
                        id="splunk-tcp-source",
                        type=ObservabilityPipelineSplunkTcpSourceType.SPLUNK_TCP,
                        tls=ObservabilityPipelineMtlsServerTlsWithClientIdentity(
                            crt_file="/path/to/cert.crt",
                            ca_file="/path/to/ca.crt",
                            key_file="/path/to/key.key",
                            verify_certificate=True,
                            client_identity=ObservabilityPipelineClientIdentityWithAllowlistFile(
                                mode=ObservabilityPipelineClientIdentityMode.AUDIT,
                                allowlist_file="client-allowlist.yaml",
                            ),
                        ),
                    ),
                ],
            ),
            name="Pipeline with Splunk TCP client identity",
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
