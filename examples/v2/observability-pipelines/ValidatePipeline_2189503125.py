"""
Validate an observability pipeline with HTTP server source client_identity inline allowlist returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.observability_pipelines_api import ObservabilityPipelinesApi
from datadog_api_client.v2.model.observability_pipeline_client_identity_allowlist import (
    ObservabilityPipelineClientIdentityAllowlist,
)
from datadog_api_client.v2.model.observability_pipeline_client_identity_mode import (
    ObservabilityPipelineClientIdentityMode,
)
from datadog_api_client.v2.model.observability_pipeline_client_identity_rule import (
    ObservabilityPipelineClientIdentityRule,
)
from datadog_api_client.v2.model.observability_pipeline_client_identity_with_inline_allowlist import (
    ObservabilityPipelineClientIdentityWithInlineAllowlist,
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
from datadog_api_client.v2.model.observability_pipeline_decoding import ObservabilityPipelineDecoding
from datadog_api_client.v2.model.observability_pipeline_filter_processor import ObservabilityPipelineFilterProcessor
from datadog_api_client.v2.model.observability_pipeline_filter_processor_type import (
    ObservabilityPipelineFilterProcessorType,
)
from datadog_api_client.v2.model.observability_pipeline_http_server_source import ObservabilityPipelineHttpServerSource
from datadog_api_client.v2.model.observability_pipeline_http_server_source_auth_strategy import (
    ObservabilityPipelineHttpServerSourceAuthStrategy,
)
from datadog_api_client.v2.model.observability_pipeline_http_server_source_type import (
    ObservabilityPipelineHttpServerSourceType,
)
from datadog_api_client.v2.model.observability_pipeline_mtls_server_tls_with_client_identity import (
    ObservabilityPipelineMtlsServerTlsWithClientIdentity,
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
                            "http-server-source",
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
                    ObservabilityPipelineHttpServerSource(
                        id="http-server-source",
                        type=ObservabilityPipelineHttpServerSourceType.HTTP_SERVER,
                        auth_strategy=ObservabilityPipelineHttpServerSourceAuthStrategy.NONE,
                        decoding=ObservabilityPipelineDecoding.DECODE_JSON,
                        tls=ObservabilityPipelineMtlsServerTlsWithClientIdentity(
                            crt_file="/path/to/cert.crt",
                            ca_file="/path/to/ca.crt",
                            key_file="/path/to/key.key",
                            verify_certificate=True,
                            client_identity=ObservabilityPipelineClientIdentityWithInlineAllowlist(
                                mode=ObservabilityPipelineClientIdentityMode.ENFORCE,
                                allowlist=ObservabilityPipelineClientIdentityAllowlist(
                                    rules=[
                                        ObservabilityPipelineClientIdentityRule(
                                            name="collectors",
                                            dns_sans=[
                                                "*.collectors.example.com",
                                            ],
                                        ),
                                    ],
                                ),
                            ),
                        ),
                    ),
                ],
            ),
            name="Pipeline with HTTP server client identity",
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
