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
    from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_acl import (
        ObservabilityPipelineGoogleCloudStorageDestinationAcl,
    )
    from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_archive_search import (
        ObservabilityPipelineGoogleCloudStorageDestinationArchiveSearch,
    )
    from datadog_api_client.v2.model.observability_pipeline_gcp_auth import ObservabilityPipelineGcpAuth
    from datadog_api_client.v2.model.observability_pipeline_buffer_options import ObservabilityPipelineBufferOptions
    from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_compression import (
        ObservabilityPipelineGoogleCloudStorageDestinationCompression,
    )
    from datadog_api_client.v2.model.observability_pipeline_metadata_entry import ObservabilityPipelineMetadataEntry
    from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_storage_class import (
        ObservabilityPipelineGoogleCloudStorageDestinationStorageClass,
    )
    from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_type import (
        ObservabilityPipelineGoogleCloudStorageDestinationType,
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
    from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_compression_zstd import (
        ObservabilityPipelineGoogleCloudStorageDestinationCompressionZstd,
    )
    from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_compression_gzip import (
        ObservabilityPipelineGoogleCloudStorageDestinationCompressionGzip,
    )


class ObservabilityPipelineGoogleCloudStorageDestination(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_acl import (
            ObservabilityPipelineGoogleCloudStorageDestinationAcl,
        )
        from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_archive_search import (
            ObservabilityPipelineGoogleCloudStorageDestinationArchiveSearch,
        )
        from datadog_api_client.v2.model.observability_pipeline_gcp_auth import ObservabilityPipelineGcpAuth
        from datadog_api_client.v2.model.observability_pipeline_buffer_options import ObservabilityPipelineBufferOptions
        from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_compression import (
            ObservabilityPipelineGoogleCloudStorageDestinationCompression,
        )
        from datadog_api_client.v2.model.observability_pipeline_metadata_entry import ObservabilityPipelineMetadataEntry
        from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_storage_class import (
            ObservabilityPipelineGoogleCloudStorageDestinationStorageClass,
        )
        from datadog_api_client.v2.model.observability_pipeline_google_cloud_storage_destination_type import (
            ObservabilityPipelineGoogleCloudStorageDestinationType,
        )

        return {
            "acl": (ObservabilityPipelineGoogleCloudStorageDestinationAcl,),
            "archive_search": (ObservabilityPipelineGoogleCloudStorageDestinationArchiveSearch,),
            "auth": (ObservabilityPipelineGcpAuth,),
            "bucket": (str,),
            "buffer": (ObservabilityPipelineBufferOptions,),
            "compression": (ObservabilityPipelineGoogleCloudStorageDestinationCompression,),
            "id": (str,),
            "inputs": ([str],),
            "key_prefix": (str,),
            "metadata": ([ObservabilityPipelineMetadataEntry],),
            "storage_class": (ObservabilityPipelineGoogleCloudStorageDestinationStorageClass,),
            "type": (ObservabilityPipelineGoogleCloudStorageDestinationType,),
        }

    attribute_map = {
        "acl": "acl",
        "archive_search": "archive_search",
        "auth": "auth",
        "bucket": "bucket",
        "buffer": "buffer",
        "compression": "compression",
        "id": "id",
        "inputs": "inputs",
        "key_prefix": "key_prefix",
        "metadata": "metadata",
        "storage_class": "storage_class",
        "type": "type",
    }

    def __init__(
        self_,
        bucket: str,
        id: str,
        inputs: List[str],
        storage_class: ObservabilityPipelineGoogleCloudStorageDestinationStorageClass,
        type: ObservabilityPipelineGoogleCloudStorageDestinationType,
        acl: Union[ObservabilityPipelineGoogleCloudStorageDestinationAcl, UnsetType] = unset,
        archive_search: Union[
            ObservabilityPipelineGoogleCloudStorageDestinationArchiveSearch, none_type, UnsetType
        ] = unset,
        auth: Union[ObservabilityPipelineGcpAuth, UnsetType] = unset,
        buffer: Union[
            ObservabilityPipelineBufferOptions,
            ObservabilityPipelineDiskBufferOptions,
            ObservabilityPipelineMemoryBufferOptions,
            ObservabilityPipelineMemoryBufferSizeOptions,
            UnsetType,
        ] = unset,
        compression: Union[
            ObservabilityPipelineGoogleCloudStorageDestinationCompression,
            ObservabilityPipelineGoogleCloudStorageDestinationCompressionZstd,
            ObservabilityPipelineGoogleCloudStorageDestinationCompressionGzip,
            UnsetType,
        ] = unset,
        key_prefix: Union[str, UnsetType] = unset,
        metadata: Union[List[ObservabilityPipelineMetadataEntry], UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``google_cloud_storage`` destination stores logs in a Google Cloud Storage (GCS) bucket.
        It requires a bucket name, Google Cloud authentication, and metadata fields.

        **Supported pipeline types:** logs

        :param acl: Access control list setting for objects written to the bucket.
        :type acl: ObservabilityPipelineGoogleCloudStorageDestinationAcl, optional

        :param archive_search: Archive Search settings for this Google Cloud Storage destination.
            The object and its fields are optional and accept null.
            The API matches field names case-insensitively and can return the names as submitted.
            Use the documented spelling with generated clients.
        :type archive_search: ObservabilityPipelineGoogleCloudStorageDestinationArchiveSearch, none_type, optional

        :param auth: Google Cloud credentials used to authenticate with Google Cloud Storage.
        :type auth: ObservabilityPipelineGcpAuth, optional

        :param bucket: Name of the GCS bucket.
        :type bucket: str

        :param buffer: Configuration for buffer settings on destination components.
        :type buffer: ObservabilityPipelineBufferOptions, optional

        :param compression: Compression configuration for archived logs. When omitted, logs are compressed with gzip
            for backward compatibility.
        :type compression: ObservabilityPipelineGoogleCloudStorageDestinationCompression, optional

        :param id: Unique identifier for the destination component.
        :type id: str

        :param inputs: A list of component IDs whose output is used as the ``input`` for this component.
        :type inputs: [str]

        :param key_prefix: Optional prefix for object keys within the GCS bucket.
        :type key_prefix: str, optional

        :param metadata: Custom metadata to attach to each object uploaded to the GCS bucket.
        :type metadata: [ObservabilityPipelineMetadataEntry], optional

        :param storage_class: Storage class used for objects stored in GCS.
        :type storage_class: ObservabilityPipelineGoogleCloudStorageDestinationStorageClass

        :param type: The destination type. Always ``google_cloud_storage``.
        :type type: ObservabilityPipelineGoogleCloudStorageDestinationType
        """
        if acl is not unset:
            kwargs["acl"] = acl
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
        if metadata is not unset:
            kwargs["metadata"] = metadata
        super().__init__(kwargs)

        self_.bucket = bucket
        self_.id = id
        self_.inputs = inputs
        self_.storage_class = storage_class
        self_.type = type
