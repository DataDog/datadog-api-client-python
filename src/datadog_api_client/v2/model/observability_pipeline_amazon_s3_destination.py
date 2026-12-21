# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_archive_search import (
        ObservabilityPipelineAmazonS3DestinationArchiveSearch,
    )
    from datadog_api_client.v2.model.observability_pipeline_aws_auth import ObservabilityPipelineAwsAuth
    from datadog_api_client.v2.model.observability_pipeline_buffer_options import ObservabilityPipelineBufferOptions
    from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_compression import (
        ObservabilityPipelineAmazonS3DestinationCompression,
    )
    from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_server_side_encryption import (
        ObservabilityPipelineAmazonS3DestinationServerSideEncryption,
    )
    from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_storage_class import (
        ObservabilityPipelineAmazonS3DestinationStorageClass,
    )
    from datadog_api_client.v2.model.observability_pipeline_tls import ObservabilityPipelineTls
    from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_type import (
        ObservabilityPipelineAmazonS3DestinationType,
    )
    from datadog_api_client.v2.model.observability_pipeline_disk_buffer_options import (
        ObservabilityPipelineDiskBufferOptions,
    )
    from datadog_api_client.v2.model.observability_pipeline_memory_buffer_options import (
        ObservabilityPipelineMemoryBufferOptions,
    )
    from datadog_api_client.v2.model.observability_pipeline_memory_buffer_size_options import (
        ObservabilityPipelineMemoryBufferSizeOptions,
    )
    from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_compression_zstd import (
        ObservabilityPipelineAmazonS3DestinationCompressionZstd,
    )
    from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_compression_gzip import (
        ObservabilityPipelineAmazonS3DestinationCompressionGzip,
    )


class ObservabilityPipelineAmazonS3Destination(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_archive_search import (
            ObservabilityPipelineAmazonS3DestinationArchiveSearch,
        )
        from datadog_api_client.v2.model.observability_pipeline_aws_auth import ObservabilityPipelineAwsAuth
        from datadog_api_client.v2.model.observability_pipeline_buffer_options import ObservabilityPipelineBufferOptions
        from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_compression import (
            ObservabilityPipelineAmazonS3DestinationCompression,
        )
        from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_server_side_encryption import (
            ObservabilityPipelineAmazonS3DestinationServerSideEncryption,
        )
        from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_storage_class import (
            ObservabilityPipelineAmazonS3DestinationStorageClass,
        )
        from datadog_api_client.v2.model.observability_pipeline_tls import ObservabilityPipelineTls
        from datadog_api_client.v2.model.observability_pipeline_amazon_s3_destination_type import (
            ObservabilityPipelineAmazonS3DestinationType,
        )

        return {
            "archive_search": (ObservabilityPipelineAmazonS3DestinationArchiveSearch,),
            "auth": (ObservabilityPipelineAwsAuth,),
            "bucket": (str,),
            "buffer": (ObservabilityPipelineBufferOptions,),
            "compression": (ObservabilityPipelineAmazonS3DestinationCompression,),
            "id": (str,),
            "inputs": ([str],),
            "key_prefix": (str,),
            "region": (str,),
            "server_side_encryption": (ObservabilityPipelineAmazonS3DestinationServerSideEncryption,),
            "ssekms_key_id": (str,),
            "storage_class": (ObservabilityPipelineAmazonS3DestinationStorageClass,),
            "tls": (ObservabilityPipelineTls,),
            "type": (ObservabilityPipelineAmazonS3DestinationType,),
        }

    attribute_map = {
        "archive_search": "archive_search",
        "auth": "auth",
        "bucket": "bucket",
        "buffer": "buffer",
        "compression": "compression",
        "id": "id",
        "inputs": "inputs",
        "key_prefix": "key_prefix",
        "region": "region",
        "server_side_encryption": "server_side_encryption",
        "ssekms_key_id": "ssekms_key_id",
        "storage_class": "storage_class",
        "tls": "tls",
        "type": "type",
    }

    def __init__(
        self_,
        bucket: str,
        id: str,
        inputs: List[str],
        region: str,
        storage_class: ObservabilityPipelineAmazonS3DestinationStorageClass,
        type: ObservabilityPipelineAmazonS3DestinationType,
        archive_search: Union[ObservabilityPipelineAmazonS3DestinationArchiveSearch, none_type, UnsetType] = unset,
        auth: Union[ObservabilityPipelineAwsAuth, UnsetType] = unset,
        buffer: Union[
            ObservabilityPipelineBufferOptions,
            ObservabilityPipelineDiskBufferOptions,
            ObservabilityPipelineMemoryBufferOptions,
            ObservabilityPipelineMemoryBufferSizeOptions,
            UnsetType,
        ] = unset,
        compression: Union[
            ObservabilityPipelineAmazonS3DestinationCompression,
            ObservabilityPipelineAmazonS3DestinationCompressionZstd,
            ObservabilityPipelineAmazonS3DestinationCompressionGzip,
            UnsetType,
        ] = unset,
        key_prefix: Union[str, UnsetType] = unset,
        server_side_encryption: Union[ObservabilityPipelineAmazonS3DestinationServerSideEncryption, UnsetType] = unset,
        ssekms_key_id: Union[str, UnsetType] = unset,
        tls: Union[ObservabilityPipelineTls, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``amazon_s3`` destination sends your logs in Datadog-rehydratable format to an Amazon S3 bucket for archiving.

        **Supported pipeline types:** logs

        :param archive_search: Archive Search settings for this Amazon S3 destination.
            The object and its fields are optional and accept null.
            The API matches field names case-insensitively and can return the names as submitted.
            Use the documented spelling with generated clients.
        :type archive_search: ObservabilityPipelineAmazonS3DestinationArchiveSearch, none_type, optional

        :param auth: AWS authentication credentials used for accessing AWS services such as S3.
            If omitted, the system’s default credentials are used (for example, the IAM role and environment variables).
        :type auth: ObservabilityPipelineAwsAuth, optional

        :param bucket: S3 bucket name.
        :type bucket: str

        :param buffer: Configuration for buffer settings on destination components.
        :type buffer: ObservabilityPipelineBufferOptions, optional

        :param compression: Compression configuration for archived logs. When omitted, logs are compressed with gzip
            for backward compatibility.
        :type compression: ObservabilityPipelineAmazonS3DestinationCompression, optional

        :param id: Unique identifier for the destination component.
        :type id: str

        :param inputs: A list of component IDs whose output is used as the ``input`` for this component.
        :type inputs: [str]

        :param key_prefix: Optional prefix for object keys.
        :type key_prefix: str, optional

        :param region: AWS region of the S3 bucket.
        :type region: str

        :param server_side_encryption: Server-side encryption type for Amazon S3.
        :type server_side_encryption: ObservabilityPipelineAmazonS3DestinationServerSideEncryption, optional

        :param ssekms_key_id: The AWS KMS key ID used for SSE-KMS encryption.
            Only applies when ``server_side_encryption`` is set to ``aws:kms``.
        :type ssekms_key_id: str, optional

        :param storage_class: S3 storage class.
        :type storage_class: ObservabilityPipelineAmazonS3DestinationStorageClass

        :param tls: Configuration for enabling TLS encryption between the pipeline component and external services.
        :type tls: ObservabilityPipelineTls, optional

        :param type: The destination type. Always ``amazon_s3``.
        :type type: ObservabilityPipelineAmazonS3DestinationType
        """
        if archive_search is not unset:
            kwargs["archive_search"] = archive_search
        if auth is not unset:
            kwargs["auth"] = auth
        if buffer is not unset:
            kwargs["buffer"] = buffer
        if compression is not unset:
            kwargs["compression"] = compression
        if key_prefix is not unset:
            kwargs["key_prefix"] = key_prefix
        if server_side_encryption is not unset:
            kwargs["server_side_encryption"] = server_side_encryption
        if ssekms_key_id is not unset:
            kwargs["ssekms_key_id"] = ssekms_key_id
        if tls is not unset:
            kwargs["tls"] = tls
        super().__init__(kwargs)

        self_.bucket = bucket
        self_.id = id
        self_.inputs = inputs
        self_.region = region
        self_.storage_class = storage_class
        self_.type = type
