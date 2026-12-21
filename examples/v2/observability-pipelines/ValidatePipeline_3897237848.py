"""
Validate an observability pipeline with Archive Search destinations returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.observability_pipelines_api import ObservabilityPipelinesApi
from datadog_api_client.v2.model.azure_storage_destination import AzureStorageDestination
from datadog_api_client.v2.model.azure_storage_destination_archive_search import AzureStorageDestinationArchiveSearch
from datadog_api_client.v2.model.azure_storage_destination_type import AzureStorageDestinationType
from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination import (
    ObservabilityPipelineAmazonS3Destination,
)
from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_archive_search import (
    ObservabilityPipelineAmazonS3DestinationArchiveSearch,
)
from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_storage_class import (
    ObservabilityPipelineAmazonS3DestinationStorageClass,
)
from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_type import (
    ObservabilityPipelineAmazonS3DestinationType,
)
from datadog_api_client.v2.model.observability_pipeline_config import ObservabilityPipelineConfig
from datadog_api_client.v2.model.observability_pipeline_config_pipeline_type import (
    ObservabilityPipelineConfigPipelineType,
)
from datadog_api_client.v2.model.observability_pipeline_data_attributes import ObservabilityPipelineDataAttributes
from datadog_api_client.v2.model.observability_pipeline_datadog_agent_source import (
    ObservabilityPipelineDatadogAgentSource,
)
from datadog_api_client.v2.model.observability_pipeline_datadog_agent_source_type import (
    ObservabilityPipelineDatadogAgentSourceType,
)
from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination import (
    ObservabilityPipelineGoogleCloudStorageDestination,
)
from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_archive_search import (
    ObservabilityPipelineGoogleCloudStorageDestinationArchiveSearch,
)
from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_storage_class import (
    ObservabilityPipelineGoogleCloudStorageDestinationStorageClass,
)
from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_type import (
    ObservabilityPipelineGoogleCloudStorageDestinationType,
)
from datadog_api_client.v2.model.observability_pipeline_spec import ObservabilityPipelineSpec
from datadog_api_client.v2.model.observability_pipeline_spec_data import ObservabilityPipelineSpecData

body = ObservabilityPipelineSpec(
    data=ObservabilityPipelineSpecData(
        type="pipelines",
        attributes=ObservabilityPipelineDataAttributes(
            name="Pipeline with Archive Search destinations",
            config=ObservabilityPipelineConfig(
                pipeline_type=ObservabilityPipelineConfigPipelineType.LOGS,
                sources=[
                    ObservabilityPipelineDatadogAgentSource(
                        id="logs-source",
                        type=ObservabilityPipelineDatadogAgentSourceType.DATADOG_AGENT,
                    ),
                ],
                destinations=[
                    ObservabilityPipelineAmazonS3Destination(
                        id="amazon_s3-archive",
                        inputs=[
                            "logs-source",
                        ],
                        type=ObservabilityPipelineAmazonS3DestinationType.AMAZON_S3,
                        archive_search=ObservabilityPipelineAmazonS3DestinationArchiveSearch(
                            enabled=False,
                            account_id="123456789012",
                            role_name="",
                            reconciled_archive_record_id="test-archive-s3",
                        ),
                        bucket="test-archive",
                        region="us-east-1",
                        storage_class=ObservabilityPipelineAmazonS3DestinationStorageClass.STANDARD,
                        key_prefix="logs/",
                    ),
                    ObservabilityPipelineGoogleCloudStorageDestination(
                        id="google_cloud_storage-archive",
                        inputs=[
                            "logs-source",
                        ],
                        type=ObservabilityPipelineGoogleCloudStorageDestinationType.GOOGLE_CLOUD_STORAGE,
                        archive_search=ObservabilityPipelineGoogleCloudStorageDestinationArchiveSearch(
                            client_email="test-archive@example.com",
                            project_id=None,
                        ),
                        bucket="test-archive",
                        storage_class=ObservabilityPipelineGoogleCloudStorageDestinationStorageClass.STANDARD,
                    ),
                    AzureStorageDestination(
                        id="azure_storage-archive",
                        inputs=[
                            "logs-source",
                        ],
                        type=AzureStorageDestinationType.AZURE_STORAGE,
                        archive_search=AzureStorageDestinationArchiveSearch(
                            enabled=True,
                            tenant_id="test-tenant",
                            client_id="test-client",
                            storage_account="teststorage",
                        ),
                        container_name="test-archive",
                    ),
                ],
            ),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ObservabilityPipelinesApi(api_client)
    response = api_instance.validate_pipeline(body=body)

    print(response)
